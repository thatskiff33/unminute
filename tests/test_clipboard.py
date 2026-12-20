# tests/test_clipboard.py
# workspace/clipboard.py against stand-ins for user32 and kernel32, so every
# failure path can be reached without touching the real clipboard (audit of
# 7 Dec 2026, L26): what a failed copy frees, when the clipboard is closed,
# when the sequence number is read, and that a clear touches only the app's
# own, unchanged copy. The round trips on the real Windows clipboard are in
# tests/test_handoff.py and tests/test_policy.py.
#   python tools/run_tests.py --only test_clipboard

import ctypes
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from workspace import clipboard  # noqa: E402
from workspace.clipboard import ClipboardError  # noqa: E402

FIRST_FORMAT = 0xC000               # where registered clipboard formats start


class FakeKernel32:
    """Global memory: real buffers, so what was copied can be read back, and
    a record of every block still allocated."""

    def __init__(self, calls, fail_alloc_at=None):
        self.calls, self.fail_alloc_at = calls, fail_alloc_at
        self.allocated, self.live, self.buffers = 0, set(), {}

    def GlobalAlloc(self, flags, size):
        self.allocated += 1
        if self.allocated == self.fail_alloc_at:
            return 0
        handle = 0x1000 * self.allocated
        self.buffers[handle] = ctypes.create_string_buffer(size)
        self.live.add(handle)
        return handle

    def GlobalLock(self, handle):
        return ctypes.addressof(self.buffers[handle])

    def GlobalUnlock(self, handle):
        return 1

    def GlobalFree(self, handle):
        self.live.remove(handle)        # KeyError: freed twice, or never allocated
        return 0


class FakeUser32:
    """The clipboard: which calls were made, in order, and what it holds."""

    def __init__(self, calls, kernel32, open_ok=True, empty_ok=True, refuse=(),
                 changes_on_open=False):
        self.calls, self.kernel32 = calls, kernel32
        self.open_ok, self.empty_ok, self.refuse = open_ok, empty_ok, set(refuse)
        self.changes_on_open = changes_on_open
        self.sequence, self.is_open, self.formats, self.holds = 40, False, [], {}

    def OpenClipboard(self, window):
        self.calls.append("open")
        if self.changes_on_open:        # another program copied just before
            self.sequence += 1
        self.is_open = bool(self.open_ok)
        return 1 if self.open_ok else 0

    def _must_be_open(self, call):
        if not self.is_open:
            raise AssertionError(f"{call} without the clipboard open")

    def CloseClipboard(self):
        self.calls.append("close")
        self._must_be_open("CloseClipboard")
        self.is_open = False
        if self.holds:
            self.sequence += 3          # Windows adds the formats it converts text to
        return 1

    def EmptyClipboard(self):
        self.calls.append("empty")
        self._must_be_open("EmptyClipboard")
        if not self.empty_ok:
            return 0
        self.holds = {}
        self.sequence += 1
        return 1

    def SetClipboardData(self, fmt, handle):
        self.calls.append(("set", fmt))
        self._must_be_open("SetClipboardData")
        if fmt in self.refuse:
            return 0
        self.holds[fmt] = handle        # the clipboard owns the block now
        self.sequence += 1
        return handle

    def RegisterClipboardFormatW(self, name):
        if name not in self.formats:
            self.formats.append(name)
        return FIRST_FORMAT + self.formats.index(name)

    def GetClipboardSequenceNumber(self):
        self.calls.append("sequence")
        return self.sequence


class ClipboardTests(unittest.TestCase):
    def fakes(self, fail_alloc_at=None, **user):
        calls = []
        kernel32 = FakeKernel32(calls, fail_alloc_at)
        user32 = FakeUser32(calls, kernel32, **user)
        for patch in (mock.patch.object(clipboard, "_api", lambda: (user32, kernel32)),
                      mock.patch.object(clipboard.sys, "platform", "win32"),
                      mock.patch.object(clipboard.time, "sleep", lambda s: None)):
            patch.start()
            self.addCleanup(patch.stop)
        return user32, kernel32, calls

    def leaked(self, user32, kernel32):
        """Blocks still allocated that the clipboard does not own."""
        return kernel32.live - set(user32.holds.values())

    # -- copy -------------------------------------------------------------------

    def test_a_copy_puts_the_text_and_the_history_exclusions(self):
        # The exclusion formats, exactly as they are (K3; docs/SECURITY_MODEL.md T17).
        user32, kernel32, calls = self.fakes()
        clipboard.copy_text("Kia ora")
        self.assertEqual(user32.formats, ["ExcludeClipboardContentFromMonitorProcessing",
                                          "CanIncludeInClipboardHistory",
                                          "CanUploadToCloudClipboard"])
        self.assertEqual(calls[:6], ["open", "empty", ("set", clipboard.CF_UNICODETEXT),
                                     ("set", FIRST_FORMAT), ("set", FIRST_FORMAT + 1),
                                     ("set", FIRST_FORMAT + 2)])
        held = {fmt: kernel32.buffers[h].raw for fmt, h in user32.holds.items()}
        self.assertEqual(held.pop(clipboard.CF_UNICODETEXT), "Kia ora\0".encode("utf-16-le"))
        self.assertEqual(set(held.values()), {b"\0\0\0\0"})      # each a DWORD 0
        self.assertEqual(len(held), 3)
        self.assertEqual(self.leaked(user32, kernel32), set())
        self.assertFalse(user32.is_open)

    def test_the_sequence_number_is_read_once_the_clipboard_is_closed(self):
        # Closing changes the number (Windows adds the formats it converts
        # the text to: measured on Windows 11 on 7 Dec 2026, 3 higher after
        # the close than just before it). A number read before the close
        # would never match again, and the policy clear
        # (ClipboardClearMinutes) would never clear. So it is read once, as
        # the first call after the close.
        user32, _, calls = self.fakes()
        sequence = clipboard.copy_text("text")
        self.assertEqual(sequence, user32.sequence)
        self.assertEqual(calls[-2:], ["close", "sequence"])
        self.assertEqual(calls.count("sequence"), 1)
        self.assertTrue(clipboard.clear_if_unchanged(sequence))

    def test_a_busy_clipboard_frees_what_was_allocated(self):
        # L26: the clipboard was opened outside the try, so a clipboard another
        # program held left the text and the three marks allocated.
        user32, kernel32, calls = self.fakes(open_ok=False)
        with self.assertRaisesRegex(ClipboardError, "in use by another program"):
            clipboard.copy_text("handoff text")
        self.assertEqual(kernel32.allocated, 4)
        self.assertEqual(kernel32.live, set())
        self.assertEqual(set(calls), {"open"})              # never emptied, set or closed

    def test_a_failed_copy_closes_the_clipboard_and_frees_what_it_did_not_take(self):
        user32, kernel32, calls = self.fakes(empty_ok=False)
        with self.assertRaisesRegex(ClipboardError, "Copying failed"):
            clipboard.copy_text("handoff text")
        self.assertEqual((kernel32.live, calls), (set(), ["open", "empty", "close"]))
        user32, kernel32, calls = self.fakes(refuse=[clipboard.CF_UNICODETEXT])
        with self.assertRaisesRegex(ClipboardError, "Copying failed"):
            clipboard.copy_text("handoff text")
        self.assertEqual((kernel32.live, calls[-1], calls.count("close")), (set(), "close", 1))

    def test_a_mark_the_clipboard_refuses_is_freed_and_the_copy_stands(self):
        # Best effort (T17): a failure to add a mark is ignored.
        user32, kernel32, _ = self.fakes(refuse=[FIRST_FORMAT + 1])
        self.assertEqual(clipboard.copy_text("text"), user32.sequence)
        self.assertEqual(sorted(user32.holds), [clipboard.CF_UNICODETEXT, FIRST_FORMAT,
                                                FIRST_FORMAT + 2])
        self.assertEqual(self.leaked(user32, kernel32), set())

    def test_no_memory_for_a_mark_leaves_the_clipboard_untouched(self):
        for failing in (1, 3):                              # the text; the second mark
            user32, kernel32, calls = self.fakes(fail_alloc_at=failing)
            with self.assertRaisesRegex(ClipboardError, "Not enough memory"):
                clipboard.copy_text("text")
            self.assertEqual((kernel32.live, calls), (set(), []), failing)

    # -- the policy clear ----------------------------------------------------------

    def test_a_clear_touches_only_the_unchanged_copy(self):
        # K3: cleared only by policy, and only if nothing else was copied since.
        user32, _, calls = self.fakes()
        ours = clipboard.copy_text("text")
        del calls[:]
        self.assertFalse(clipboard.clear_if_unchanged(0))           # nothing to clear
        self.assertFalse(clipboard.clear_if_unchanged(ours - 1))    # something else since
        self.assertNotIn("open", calls)
        self.assertTrue(user32.holds)
        user32.changes_on_open = True                               # copied while opening
        self.assertFalse(clipboard.clear_if_unchanged(ours))
        self.assertEqual((calls[-3:], bool(user32.holds)), (["open", "sequence", "close"], True))
        user32.changes_on_open = False
        self.assertTrue(clipboard.clear_if_unchanged(user32.sequence))
        self.assertEqual((user32.holds, user32.is_open), ({}, False))

    def test_a_clear_of_a_busy_clipboard_says_so(self):
        # The caller retries (workspace/handoff_ws.py): the copy is still there.
        user32, _, _ = self.fakes()
        ours = clipboard.copy_text("text")
        user32.open_ok = False
        with self.assertRaisesRegex(ClipboardError, "in use by another program"):
            clipboard.clear_if_unchanged(ours)
        self.assertTrue(user32.holds)


if __name__ == "__main__":
    unittest.main()
