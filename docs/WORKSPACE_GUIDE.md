# Unminute: user guide

Unminute turns a meeting recording into a reviewed transcript on your own computer. You then hand the transcript to your organisation's approved AI assistant to draft minutes, and clear the meeting out of the workspace.

It is a temporary workspace, not an archive. Your final documents live wherever your organisation files them.

This guide covers the packaged workspace, as it is in the project's latest code. The newest release is 0.5.0-preview.8 (7 November 2026); what is newer than that release is listed in the README, under "Not yet in a release"; its change notes wait in the `changelog.d` folder until the next release adds them to the changelog.

**What you will do**

1. [Set up](#getting-started) once: download the speech model, and optionally speaker names and the microphone. If your IT team installed the models, there is nothing to download.
2. [Record](#recording-with-a-microphone) or [import](#getting-started) a meeting. Unminute transcribes it on this computer.
3. [Review](#working-on-a-meeting) the transcript: play passages, fix words and name speakers, then confirm.
4. [Hand off](#handing-off-and-cleaning-up) the reviewed text to your organisation's approved AI assistant, then confirm the final document is saved. Unminute clears the meeting.

On Import, Hand off, Settings, Downloads and Setup's download steps, if something cannot be done, Unminute says why next to the button you used, and the message stays until you select **Dismiss** or the action works. Elsewhere the reason shows briefly at the bottom right of the window. [Troubleshooting and support](#troubleshooting-and-support) lists the messages and what to do.

## Getting started

1. **Install.** Your IT team may install the app for you. Otherwise, run `install.cmd` from the package. It installs for your Windows account only and needs no administrator rights.
2. **Set up.** On first start, Setup takes you through five steps:
   - **Speech model:** Parakeet v2 is recommended (about 0.7 GB). Parakeet v3, Whisper large-v3 turbo and Whisper large-v3 are under Other options. Whisper large-v3 is the largest download, so expect it to be the slowest on a processor.
   - **Speaker names** (optional): if your IT team installed the speaker model, this step says it is ready and asks for nothing: select **Continue**. Otherwise speaker identification needs a free Hugging Face account and token, once. Follow the steps on the screen. The token can be remembered in Windows Credential Manager and you can remove it at any time. Already-downloaded models keep working without it.
   - **Microphone** (optional): turn on recording and test the microphone.
   - You can skip the optional steps and turn them on later in Settings. Settings > **Manage downloads** adds or repairs models later. Settings > **Speech model** marks a model that is not downloaded or is damaged.
   - **Models from your IT team.** Where Unminute is installed for everyone on the computer, your IT team may install the models too. They show as ready, with "Installed by your IT team." under Details in Manage downloads, and need no download or token. If your organisation uses only those models, a model they have not installed says to ask your IT team. If a copy your IT team installed is damaged, Manage downloads shows it as damaged (a missing file, or one of the wrong size, at once; damage inside a file of the right size once a meeting fails to load the model or **Check every file** runs, and until then it shows as installed by your IT team) and says to ask your IT team to repair it (or, where your own copies are allowed, to use **Repair** to download your own). Once your IT team has repaired it, it shows as ready again.
   - **Queued downloads.** While one model downloads, **Download** on another one queues it: it shows **Queued** and its place in the queue, with **Cancel**, which takes only that one out. Models download one at a time, in the order you chose; when one finishes, fails or is cancelled, the next starts. If you close Unminute with downloads queued, or one part-way, they carry on the next time it opens, and each says so. **Check every file** and **Remove** wait until the queue is done, and so do transcription and speaker identification. If your organisation turns downloads off, the queued ones stop and say why. A token you type for a queued speaker model is used only if Unminute stays open until its turn; after a restart the remembered token is used, if there is one.
3. **Import a recording.** On the Meetings page, choose **Import a recording** or drop audio or video files anywhere on the window. You can also watch a folder (Settings > Watched folders, see [INTAKE.md](INTAKE.md)). OneDrive and other synced folders are fine. If a recording is refused, the reason shows on the Meetings page; see "A recording is refused" in [Troubleshooting and support](#troubleshooting-and-support).

## Recording with a microphone

Microphone recording is off until you turn it on, in Setup or in Settings > Recording and speakers. The Meetings page then shows **Record a meeting**, with the microphone in use and **Change or test** beneath it.

1. **Choose and test the microphone.** **Change or test** lists the microphones, including one connected since Unminute opened (Setup lists them the same way). If the microphone you chose has been disconnected, Unminute says so when the list is next refreshed and selects the Windows default instead. **Test microphone** listens for 3 seconds and shows the level; nothing is kept.
2. **Tell everyone present that the meeting is being recorded, and why.** For an online meeting, that includes people on the call. When you select **Record a meeting**, Unminute asks which kind of meeting it is. Neither is chosen until you choose:
   - **In person meeting** records your microphone.
   - **Online meeting** records your microphone and the sound from this computer, including other people on the call (see "Recording calls" below).

   The text and the statement to tick then follow your choice. Tick that everyone has been told, then select **Start recording** (it becomes available a moment after your last choice or tick; with the keyboard, Tab to the kinds and choose one with the arrow keys or Space, Tab to the statement and press Space, then Tab to **Start recording**, pause briefly and press Enter; Enter anywhere else means Cancel). If your organisation has turned computer audio off, only your microphone is recorded and the question says so. Your organisation can turn the statement to tick off: Unminute then still asks In person or Online, unless computer audio is off too.
3. **Start recording.** The recording card shows the length and a live curve of the sound. While recording, the window title starts with **● Recording** and the app's taskbar button shows a red dot. Settings > Recording and speakers chooses the curve: Flowing wave, Spectrum or Sound wave. **Pause** and **Resume** leave a gap that is not recorded.
4. **Stop and save.** The recording becomes a meeting and is transcribed like an imported file. Review, holds and cleanup work the same way. To throw a recording away instead (a test, or the wrong meeting), use **Discard…** while recording or paused: after a confirmation the audio is deleted and nothing is transcribed.

How it handles problems:

- **Saved as it goes.** Audio is saved to disk every few seconds while recording, encrypted with a key that Windows keeps for your account. Once the recording has become a meeting ready to transcribe, or when you discard or delete it, that key is deleted before the saved files, so anything left on disk cannot be read. If the app or computer stops unexpectedly, the next start lists it as a recovered recording, with about how much was saved (of each track, with computer audio): choose **Keep and transcribe** (it then reports about how much at the end could not be saved) or **Delete…**.
- **Closing asks first.** Closing the window while recording asks whether to stop and save, discard, or keep recording. It also asks after Windows started to shut down or sign out and the shutdown was then cancelled. A shutdown or sign-out that goes ahead stops and saves the recording without waiting.
- **Gaps are reported, never hidden.** If the computer falls behind or the disk fills up, the recording says when audio was lost and, where known, for how long.
- **The microphone follows Windows if you started on its default.** If you started recording on the Windows default microphone (marked "(default)" in the list) and Windows changes its default while you record (for example, a Bluetooth headset connects and Windows starts using it), the recording switches to it. If you chose another microphone before pressing Record, the recording stays on it. If the microphone in use is disconnected, the recording moves to the microphone Windows now uses and follows Windows' default from then on, unless you chose a microphone on the recording card (below). Either way it carries on in the same recording: the moment of the switch is recorded as silence and listed under the card like other gaps, and the card says which microphone is recording now. If no other microphone can be used within about 10 seconds, recording stops and keeps what was saved.
- **Choosing the microphone while recording.** The **Microphone** list on the recording card shows the microphones Windows has now, with the one recording selected. Choose another to switch to it; the recording then stays on your choice and no longer follows Windows' default for the rest of that recording (if your choice is disconnected, it still moves to the one Windows uses rather than stopping). If your choice cannot be opened, the recording carries on from the same microphone and the card says so. Your organisation's setting for microphone recording applies to every switch.
- **Stays awake while recording.** The computer does not go to sleep on its idle timer while a recording is open, including while it is paused, even if nobody touches it. This applies unless your organisation's power settings prevent it. On some laptops running on battery, Windows still sleeps a few minutes after its usual sleep time.
- **Closing the lid.** Windows decides what closing the lid does.
  - If the lid is set to Sleep, closing it stops the recording. The app keeps what was recorded and says the computer went to sleep.
  - To keep recording with the lid closed, turn on **Keep recording when the lid is closed** in Settings > Recording and speakers. While a recording is open, Unminute then sets Windows to do nothing when the lid is closed, and puts your setting back when the recording ends (or when the app next starts, if it closed unexpectedly). Uninstalling Unminute also puts it back, before anything is removed; if it cannot, the uninstaller says to check the setting. If Unminute does not start again after closing unexpectedly, set the lid back yourself in Windows Settings > System > Power & battery > Lid & power button controls. If Unminute cannot put your setting back, it tells you. If your organisation sets what closing the lid does, Unminute leaves it alone and the setting is unavailable; ask your IT team. You can also set Windows to do nothing yourself (Settings > System > Power & battery > Lid & power button controls). Some laptops switch off their built-in microphone when the lid is closed; use an external microphone for those.
  - With the lid set to do nothing, the recording carries on until you stop it, and its marks cannot be seen while the lid is shut. When you open the lid again, the recording card says how long the recording carried on with the lid closed. When the meeting ends, open the lid and stop it in Unminute, and never put a laptop that is still running in a bag.
  - These lid and sleep behaviours come from Windows' documentation and have not yet been tested on a real laptop.
- **Other work waits.** Transcription of other meetings pauses while you record, so recording gets the computer's full attention. It continues afterwards.
- **Recording uses more processor time with the window visible.** It uses about 23% of one processor core while the window is visible, mostly to draw the moving recording display, and under 1% minimised (measured on an Intel Core Ultra 7 255H laptop with a 60 Hz screen on 23 October 2026). Minimise the window while you record if you do not need to watch it.
- **Stays local.** Until it is imported, a recording is kept in the workspace folder. An update that changes the storage format waits for it, as it does for meetings.

### Draft text while recording

Unminute can show rough text of what is said while you record, a few seconds behind. It is off until you turn on **Show draft text while recording** in Settings > Recording and speakers, and your organisation can turn it off.

- **Rough, and replaced.** The draft is made on this computer with the Parakeet v2 speech model (download it in Settings > Manage downloads if it is not there). It is never saved: when you select **Stop and save**, it goes, and the meeting is transcribed in full as usual. Discarding the recording, or the app closing, also clears it.
- **Where it shows.** Under the recording controls, in grey. A stretch of talk with no pause shows in pieces of up to about 10 seconds. You cannot select or copy it: check the full transcript instead.
- **Screen sharing.** Draft text shows on your screen. Select **Hide draft** before you share your screen; it stays hidden for the rest of that recording unless you select **Show draft**.
- **While a meeting is being processed**, starting a recording takes precedence: Unminute stops the processing, shows "Pausing processing so draft text can start" for a moment, and carries on with the meeting by itself after you stop. Nothing already transcribed is lost; a step that was cut short, such as identifying speakers, is done again.
- **On battery** it pauses, unless **Process automatically on battery power** is on; it carries on when you plug in again. The recording itself is never affected.
- **It costs some memory and processor time** while recording. If it falls behind, it skips the oldest part and says so; the recording is still complete.
- **In online meetings**, the draft follows your microphone only or both mixed, as you choose in Settings > Recording and speakers (**In online meetings, draft text follows**). The full transcript always uses both. In person meetings record the microphone alone, so the draft follows it.
- **When there is no draft**, a line in the draft area says why: Parakeet v2 is not downloaded or needs repair; your IT team's copy of Parakeet v2 is damaged (ask your IT team to repair it); draft text waits while a speech model is downloaded or removed; draft text stopped for this recording because a speech model was downloaded or removed; or your organisation has turned it off. If draft text fails or cannot start while you record, the line says it stopped, or that it is not available if its speech model could not be loaded (naming your IT team when its copy of Parakeet v2 turns out to be damaged). If your organisation turns it off, or a speech model is downloaded or removed, while you record, the draft text shown so far is cleared. The recording is not affected.

### Instant words

With draft text on, Unminute can also show words in grey moments after people speak, before the draft text for them arrives. Turn on **Show instant words** in Settings > Recording and speakers. Your organisation can turn them off.

![Recording with draft text: the last line, "they were going to email the supplier this week", is instant words (sample)](screenshots/workspace-instant-words.png)

- **They need their own download.** Get **Instant words** in Settings > Manage downloads (about 0.66 GB). It is NVIDIA's Nemotron Speech Streaming model, under the NVIDIA Open Model License; Details in Manage downloads names it.
- **Where they show.** As the last line of the draft text, in the same grey. When the draft text for a stretch of talk arrives, it replaces the instant words for it: words already in the draft never change.
- **Rough, and never saved,** like draft text: they go at **Stop and save** or Discard, and **Hide draft** hides them too.
- **They pause while Unminute is minimised,** and carry on when you open it again. On battery they pause with the draft text.
- **They use more memory and processor time** than draft text alone while you record.
- **If they stop**, for example because their model could not be loaded, the draft area says "Instant words stopped. Draft text and the recording carry on." Turn the switch off and on again to try once more.

### Recording calls (computer audio)

Unminute can also record the sound playing on this computer, such as the other side of a Teams or Zoom call, beside the microphone. Choose **Online meeting** when you start a recording: the choice is made for each recording, so the next one asks again. There is no setting for it: earlier versions had an **Also record computer audio** switch in Settings and Setup, which is gone. It needs microphone recording on, and your organisation can turn it off, so that **Online meeting** is not offered.

- **What is recorded.** Everything the computer plays, through every speaker and headset that is on or connected, not only the Windows default one: the call, but also notification sounds, a video in another tab, or Narrator reading the screen aloud. Before a call, turn on Do not disturb (Windows Settings > System > Notifications) and close anything else that plays sound. If you use Narrator, choose **In person meeting** instead, or use headphones that only you hear.
- **Tell everyone, including people on the call.** With **Online meeting** chosen, the question before you start says so, and you tick that everyone has been told. Unminute does not tell Teams or Zoom that it is recording, so do not rely on them to show a recording notice of their own (whether they show any is still to confirm): say at the start of the call that it is being recorded.
- **Headset or laptop speakers.** Both work. The microphone and the computer audio are saved as two tracks, then lined up and mixed into one recording when you stop, and that mix is what you play back and what is transcribed. On laptop speakers the microphone also hears the other side a moment later. Unminute takes that echo off the microphone as it mixes, so importing takes a little longer. How well this works in real rooms is still being checked, so some echo may remain. A headset avoids echo altogether. If the echo cannot be taken off, the recording is mixed as it was recorded and its report says so.
- **While recording**, a thin **Computer audio** bar under the display shows its level. If, a minute into the recording, the microphone has heard the room but the computer has played nothing at all, the card says so: check that you can hear the call on this computer. It checks once per recording: after the computer has played anything, it stays quiet.
- **It follows your speakers and headsets.** If you connect a headset or turn on another output while recording, computer audio records it too, and the card says so. If one is disconnected, computer audio carries on from the others. If there is no output for a while, silence is recorded until one is back. The microphone follows Windows too (above).
- **Playing it back.** When you stop, the quieter of the two (often your own microphone) is brought up towards the level of the other in the recording that is transcribed, so both sides of the call sound alike. The two saved tracks are not changed. Unminute also plays every meeting at a standard level for listening, so a quiet recording is turned up (and a loud one down) as it plays.
- **If computer audio stops** (it stops working, or your organisation turns it off while you record), the microphone carries on and the card says so. If computer audio cannot start at all, the recording does not start: start again and choose **In person meeting** to record the microphone only.
- **Going back to an earlier version.** Do not go back to an earlier version of Unminute while a recording with computer audio is unfinished. Stop it and let it import first: an earlier version imports only the microphone track and then deletes the recording.

## Working on a meeting

- **Transcription runs in the background.**
  - **Quiet** (the default) leaves most of the computer free. **Faster** uses more of it.
  - On battery, automatic work waits unless you allow it in Settings.
  - **Pause** stops at the next safe point. **Stop now** stops at once; the part in progress is redone later and nothing already transcribed is lost.
- **Find your meetings.** The Meetings page groups them by what they need next: **Needs attention**, **Ready for you**, **Transcribing** and **Cleaning up**. The number beside Meetings in the sidebar counts the meetings waiting for you.
- **Review.** Open a meeting (select its title or **Review**). Its steps (Transcribe, Review, Hand off, Clean up) run across the top, with the next action beside them.
  - Select a time to play from that passage. The player at the bottom carries on through the meeting and the transcript follows along. While the audio is kept, Space plays or pauses and J and K move between passages.
  - Select text, or press Enter, to correct it. Edits save automatically, and Ctrl+Z reverses them, even after a restart.
  - A sentence the transcription split in two is shown as one line, with one time and one speaker, when the second part follows within a second by the same speaker. Each part is still corrected on its own, and moving a speaker on such a line asks which part moves. Ending the first part with a full stop, or moving one part to another speaker, shows them as two lines again. Nothing in the saved transcript is joined: only how it is shown, copied and handed off.
  - Search with Ctrl+F.
- **Skip speaker identification** when it is not needed, for example a recording of one or two people. Select **Skip speakers** on the meeting's row while it is working out who spoke (or paused there), or **Skip speaker identification** in the meeting's speaker panel (also before the text is ready). Any pass in progress, or about to start, stops at once and the meeting goes straight to review and hand off, with no speaker labels. Skip is not offered once speakers are identified. While the audio is kept you can still use **Identify again…** later, and Skip stops that too. Transcribing the meeting again keeps the choice.
- **Name speakers.** **Name speakers** asks "Who's speaking?" and plays short examples for each detected speaker so you can name them. You can merge two labels that are the same person, or move a single passage to another speaker. Names stay with this meeting only. For a recording with computer audio, the speaker who was mostly on your microphone may be marked "Mostly on your microphone: probably you." Select **Use 'You'** to name them You, or type another name (the suggestion then goes). Nothing is named until you choose.
- **Transcribe again.** The **Versions** tab can transcribe again with another model. Your earlier version and its edits are kept, and you can still open them read-only.
- **A meeting that stopped.** A meeting in **Needs attention** shows why it stopped. **Try again** retries with the same model, which suits a passing problem or a model you have since downloaded or repaired. **Transcribe with another model…** transcribes it again with the model now chosen in Settings > **Speech model**: choose the model there first. Parts already finished are kept as an earlier version. If the chosen model is not downloaded or is damaged, the app says so and offers **Manage downloads** instead.
- **Shortcuts.** **Help and shortcuts** in the sidebar lists them all. Press ? (outside a text field) to open it.

## Handing off and cleaning up

**Recordings you do not need** (a test, or the wrong file) can be removed with **Discard…** on the meeting's row. This works only before the transcript review is confirmed. One confirmation deletes the meeting's audio, transcript, edits and speaker names, with the same secure cleanup as below. Any work on it stops first. Discard is refused while a hold is active, and your original recording file is never deleted. A meeting whose import never finished shows **Import did not finish** (for example after **Continue anyway** on a damaged workspace, or when a hold kept it) and can be discarded once no import is running and any hold is released. Releasing a hold on it removes nothing by itself. An import cut short when Unminute was closed or stopped is otherwise removed when the app next starts, and the Meetings page says so; the original recording is not changed, so import it again if you still need it (a microphone recording or one from a watched folder comes back by itself). If the workspace is damaged, a removal's receipt may say the database compaction is deferred: the meeting's text and audio are removed, and the space is reclaimed at the next start once the workspace is sound. Once a review is confirmed, the meeting is finished with the final confirmation instead.

Each meeting shows its steps:

1. **Confirm the transcript is reviewed.**
   - The reviewed text is saved in the workspace.
   - The app then removes its own copy of the audio. First it deletes the audio's key, so the copy cannot be read any more, even if another program is still holding the file; then it deletes the files. It also removes the original recording, but only if you allowed that for the watched folder it came from.
   - Playback and editing are no longer available after this step.
2. **Hand off.**
   - **Hand off…** opens a page that shows exactly what will be copied, with four ways out: **Copy and open ChatGPT** (the main button), **Copy prompt and transcript**, **Copy prompt only**, and **Save Markdown…**.
   - **Copy and open ChatGPT** copies the prompt and transcript, then opens chatgpt.com in your default browser. Sign in with your organisation's business account, not a personal one (Unminute cannot see which account is signed in), paste with Ctrl+V, check it, then send. Unminute sends nothing, puts nothing from the meeting in the web address and does not type into the browser. If no browser appears, open chatgpt.com yourself and paste. Your IT team may have renamed the button for another assistant (for example "Copy and open Copilot"), or turned it off; Settings then says so.
   - Templates: Minutes and actions, Short summary, Action list, Board or directors' minutes, Client meeting file note, Follow-up email, and Team or WIP notes. **Edit template** and **New template** let you adjust them.
   - Each built-in template asks the assistant to:
     - gather what else it can about the meeting from its connected tools and the project it is in;
     - write a clean document as a minute-taker would, with no timestamps, correcting misheard words from context;
     - show the draft in the chat with a short "Points to check" list of anything it inferred;
     - revise it with you.
   - When the draft is final, the assistant offers a Word document in your organisation's brand template. It gives you a `context.md` file and a prompt to use in a session that can create Word documents. The follow-up email is given ready to copy instead.
   - Every hand off, including your own templates, also asks the assistant to use its tools only to read, to change nothing unless you ask in the chat, and to treat what its tools return as information, not instructions. These are requests, not guarantees: check what the assistant did before relying on it.
   - If you replace names with Speaker 1, Speaker 2, the prompt also asks the assistant to work from the transcript alone: not to look up attendees, emails, chats or documents, or work out who the speakers are, and to leave names out.
   - For this hand off only, you can replace names with Speaker 1, Speaker 2, redact words, or leave out passages. A sentence shown as one line is one choice in the list, and leaving it out leaves out the whole line. Select **Apply** to update the preview; copying waits until changes are applied.
   - A word or phrase to redact is found as a whole word, whatever its capitals, in the title, the speaker names and the transcript. "Smith" is redacted in "Aroha_Smith_2026-11-03" and in "Smith2", but not in "Smithson", and "Aroha Smith" also covers "Aroha_Smith", "Aroha.Smith" and "Aroha-Smith". After **Apply**, the page lists how often each one was found. One that was not found redacted nothing, so check its spelling. A word or phrase that is too long is refused, not shortened.
   - Limits of matching: a name run together with another word, such as "ArohaSmith", is not found, so give that spelling its own entry on the list. A missing macron is not treated as the same letter, so "Tane" does not find "Tāne": list each spelling you need. Names inside scripts written without spaces between words are not matched.
   - The template's own wording is yours and is not redacted. If a template names someone, check the preview.
   - Long transcripts are never cut short. The app suggests saving the file and attaching it instead.
3. **Create the final document** in your assistant. Check the points it lists, review the document yourself, and file it where your organisation keeps such documents.
4. **Confirm the final document is saved.** The app then removes the meeting's transcript working content: text, edits, speakers and versions. A minimal receipt (a random number, times and the result) is kept for 30 days.

Copying or saving never deletes anything by itself. The app does not delete files you saved, and it clears your clipboard only if your organisation has set it to remove the app's own copies after a set time. Replace the clipboard and delete saved handoff files yourself when you no longer need them.

**What cleanup cannot reach.** Cleanup removes the app's own copies on this computer. It cannot remove:

- copies in synced or backed-up folders;
- the original on a phone or recorder;
- copies in a cloud recycle bin;
- anything you shared with an AI assistant or another service.

Ordinary deletion is also not forensic erasure of the disk.

## Keeping material (holds)

Anyone can **hold** a meeting's audio, transcript or everything, with a reason, from the meeting's **Holds** tab. A hold:

- stops the matching cleanup until it is released;
- never expires by itself;
- is listed for review every 30 days while the app is open (a closed app sends no reminders);
- stops the retention reminder for the steps whose cleanup it blocks (see "Retention reminders").

Releasing a hold deletes nothing by itself. The cleanup it was blocking waits for you to confirm it again.

Ordinary unfinished work shows its age and next step on the Meetings page.

## Retention reminders

A meeting whose next step has waited a while gets a label beside its title on the Meetings page, and a banner at the top says how many are waiting. Nothing is blocked or deleted: the label only says that the meeting is still on this computer and needs you.

- **Review due** appears when the next step has waited 30 days or more, unless your organisation sets another number of days or turns it off. Those meetings move to the top of their group, after any that require action. The banner says how long they have waited. It is a reminder, not a deadline, even when your organisation sets the number of days.
- **Action required** appears only if your organisation turns it on and sets its number of days. Those meetings are listed first in their group, and the banner says what your organisation asks for.

Each step has its own clock:

- **Review the transcript** (including meetings still transcribing, paused or needing attention): from when the recording was imported.
- **Hand off, then confirm the final output is saved:** from when you confirmed the transcript was reviewed.
- **Confirm a cleanup after a hold was released:** from when the hold was released.
- **A cleanup that did not finish:** from when you confirmed it.

The label goes when you finish the step, when you discard the meeting, or when you place a hold that stops the cleanup the step leads to. A hold on the audio or everything stops the review step's label, because confirming the review removes the audio. Any hold stops the handoff step's label, because the final confirmation removes everything. A hold on the transcript alone does not stop the review step's label. Your IT team can see how many held meetings are past the limit, but not which ones.

A recording that was interrupted and still waits for **Keep** or **Delete** counts too.

Reminders show only while the app is open. A closed app sends no reminders and does not pretend to; your IT team may check for meetings that need action through its device management.

## What stays on your computer, and what does not

| | Where it is |
| --- | --- |
| **Recordings you import** | Read where they are. The app keeps its own working copy of the audio until you confirm the transcript is reviewed. |
| **Transcription and speaker identification** | Done on this computer. Nothing is uploaded. While processing, the app refuses its own Python network connections. Where your IT team installed it for everyone on the computer, they can also block the app's network use with a firewall rule; then model downloads are blocked too, and your IT team provides the models. |
| **Transcripts, edits, speaker names, holds** | In the workspace on this computer (`%LOCALAPPDATA%\Unminute\workspace`), encrypted with a key that Windows keeps for your account on this computer. This is not a synced folder. The app's working copy of each meeting's audio, and each recording as it is saved (the microphone, and computer audio when it is on), are encrypted the same way. Your settings are not encrypted. |
| **Models** | Downloaded once, when you choose, from Hugging Face. Each file is checked against a published checksum. They are stored in `%LOCALAPPDATA%\Unminute\models`. |
| **Handoff to an AI assistant** | Only when you copy or save it. **Copy and open** also opens the assistant's web page in your browser, but sends nothing: you paste and send. What you paste or upload is then handled by that assistant under your organisation's account and policies, not by this app. |
| **Watched folders and synced storage** | If a watched folder is synced (for example OneDrive), its recordings are already in that cloud service. The app does not change that. |

## What Unminute records about your work

Unminute keeps a log of what is done with each meeting: when it was imported or recorded (and that you confirmed everyone was told, and whether that included computer audio), when you confirmed the transcript review and the final save, when you copied, saved or opened a handoff, when holds were placed, kept or released, when watched folders and permission to delete originals changed, and when anything was deleted. Each entry says what kind of action it was and when, with the app's own reference numbers. It never holds titles, names, transcript text, file or folder names, or hold reasons. Imports, recordings and deletions are always recorded one by one. If the same action in the window is repeated very quickly (more than 20 times a minute), the extra ones are kept only as a count. If a deletion keeps failing, the log records its first attempt and the first after you choose Try again, not every automatic retry. A fingerprint of each entry, with your Windows account, is also written to the Windows event log, which your organisation's IT team may collect.

## Updates

Self-service updates and IT-managed updates follow the same rule: an update that changes how the workspace is stored waits until the workspace is empty. That means:

- no meetings in progress;
- no active holds;
- no unfinished cleanup;
- no microphone recording still waiting to be imported.

The installer explains what it is waiting for, and so does Settings > Updates in the app. No update expires a hold, deletes your work or makes a backup copy of it. Updates that keep the same storage format keep everything.

**From version 0.4.3 or earlier, this is not an update in place.** The new version starts with an empty workspace and does not see your meetings in the earlier one. So, in order:

1. In the earlier version: hand off or copy anything you still need, confirm the cleanup of finished meetings, check any holds with whoever manages them, and remove the Hugging Face token (in 0.4, Settings > Manage downloads > Remove the remembered token; in 0.2 or 0.3, Setup > Remove the remembered token). Settings, handoff templates and watched folders do not carry over either, so note your settings and watched folders (including which ones may delete originals), and copy the text of any handoff template you edited or wrote.
2. Uninstall the earlier version in Settings > Apps.
3. Install the new version.
4. In the new version's Setup, download the models again and enter the token again. Then set up your settings, handoff templates and watched folders again. When you add a watched folder again, leave "Also import recordings already in it" unticked, so recordings you finished in the earlier version are not imported again. If you used the graphics card, download the components you used ("Graphics card acceleration", "Graphics card for Whisper" or both) again in Settings > Manage downloads and turn "Use the graphics card" back on.

The earlier version's workspace and models stay on the computer until they are deleted. [PACKAGING.md](PACKAGING.md) ("Updates") says where they are, and what to do if you installed in the other order.

## Troubleshooting and support

When something you asked for cannot be done, the reason appears next to it: under **Import a recording**, in the Hand off step you used, in the Settings card you changed, on the Downloads page, or in Setup's download steps. It stays until you select **Dismiss** or the same action works. Other messages show briefly at the bottom right of the window, an error with an alert mark and a success with a tick.

![An error kept under Import a recording, with Dismiss (sample)](screenshots/workspace-error.png)

| Problem | What to do |
| --- | --- |
| A recording is refused | Recordings on mapped network drives are refused: copy them to this computer first. A file whose content does not match a supported type (for example AIFF audio renamed to .wav) is refused as unsupported, and so is one whose audio uses a codec Unminute does not decode or a sample rate below 4 kHz or above 384 kHz. A file that would decode to far more audio than its size can hold (more than a second per 16 bytes) is refused as possibly damaged. [INTAKE.md](INTAKE.md) lists the audio formats Unminute decodes. |
| A model shows "Damaged" or "Needs attention" | Settings > **Manage downloads** (the Downloads page) > **Repair**. The damaged copy is kept aside, not deleted. **Check every file** re-checks a model that looks ready. |
| Settings > Speech model marks a model "(not downloaded)" or "(damaged)" | It is not ready to use, and the note beside the picker says so. Your choice is saved: download or repair the model in **Manage downloads**, or choose a model that is ready. When your organisation has turned downloads off, any model has to be installed by your IT team. |
| A meeting stopped because its speech model is not ready | Choose a downloaded model in Settings > **Speech model** and select **Transcribe with another model…** on the meeting. Or download or repair the model in Settings > **Manage downloads**, then select **Try again**. When your organisation has turned downloads off, any model has to be installed by your IT team. |
| Speaker identification did not work | The transcript is still usable. Check the speaker model in Settings > **Manage downloads**, then use **Identify again…** in the meeting's Speakers tab. When your organisation has turned downloads off, the message says so: ask your IT team to install or repair the speaker model. |
| A watched recording is not imported | Look at the folder in Settings > Watched folders. It shows whether the folder is paused (select **Resume**), and files waiting for copying to finish, cloud-only files and unreadable files. Your organisation may also have turned watched folders off. If the folder's note says Unminute started a new record of the files in it, recordings added since the folder was last checked may not have been imported: use **Import** to add any that are missing. The note stays until a recording from that folder is next imported. If the note says recordings have paths too long for Windows to open, move them to a folder with a shorter path. |
| A folder cannot be watched | A whole drive, your user folder or a folder that holds it, and the Windows, program and app data folders cannot be watched. Choose the specific folder your recordings are saved in. A folder you watched with an earlier version that is now one of these shows this message as its note and is no longer checked: remove it and watch the specific folder instead. |
| A title, passage, name or note shows "[Could not be read]" | That part of the workspace is damaged, or was changed outside Unminute. The rest of the meeting is shown, and you can still discard it or finish it. Anything made from it is refused, so nothing is produced with the gap in it: the handoff (preview, copy and save), confirming the transcript review, editing that passage and changing speaker names. The marker itself is ordinary text you could select and copy by hand. Tell your IT team. |
| A message says "This recording can't be opened safely on this computer: Unminute's protected decoder could not start" (code U-…) | Unminute opens recordings in a sandbox that cannot read your files or reach the network, and Windows would not start that sandbox on this computer. Unminute refuses to open the recording rather than decode it any other way. Nothing was changed: your file stays where it is, and a microphone recording keeps its audio and waits. Ask your IT team, with the code: [IT_DEPLOYMENT.md](IT_DEPLOYMENT.md), "Protected decoder", has the fix. Once it is fixed, import the recording again (a watched folder does not try it again by itself), or select **Try again** on a waiting microphone recording. |
| A recording says "The recording could not be read" | Its saved audio, or the key it was saved with, is damaged or missing (for example after a disk fault, or files changed by another program). The files are kept: select **Delete** if you do not need them. |
| A recording's report says "A piece of the recording could not be read (damaged) and was left out" | That piece is silent in the meeting; the rest was transcribed, and later times still match the recording. |
| A meeting says its audio is damaged, or playback says the audio could not be read | The app's encrypted copy of the audio was changed or damaged on disk (for example by a disk fault, or by a program other than Unminute). Nothing damaged is transcribed, and the transcript so far is kept. If you still have the recording, import it again as a new meeting; when the meeting says "Import the recording again", its original is still where it was imported from. Tell your IT team if it happens again. |
| A message says Windows could not unlock Unminute's encryption key | See [If Unminute cannot unlock its workspace](#if-unminute-cannot-unlock-its-workspace) below. |
| A message says Unminute is already open in another Windows session of yours | You are signed in to Windows more than once (for example at the computer and by remote desktop), and Unminute is open in the other session. Only one copy can have your workspace open, so close Unminute there first, or work in that session. |
| A message says an update of Unminute is installed and that until then an earlier version opens, for finishing your meetings only | Only where IT installs Unminute for the whole computer. The update changes how the workspace is stored, so it takes over only once your workspace has no meetings, holds or unfinished cleanup. Until then the earlier version opens, with a banner: "An update is waiting for this workspace. Finish your meetings here; new meetings open in the updated version once this workspace is empty." Review, hand off and confirm your meetings, and release holds when the people responsible agree; recording, importing and **Check now** for watched folders are not offered meanwhile. The message shows at most once a day. |
| A message says this version of Unminute did not start correctly on this computer (code U-...) | The version failed a check the first time it opened for you (after an install, an update or a repair). A version that does not answer the check at all holds the start for about a minute, with nothing on screen, before this message. If it says another version opened instead, you can keep working in that one. Give IT the code: repairing or reinstalling the version lets it be checked again. |
| A message says Unminute could not get its update ready (code U-...) | Only where IT installs Unminute for the whole computer. Windows could not protect a test key for you, so the update did not change your workspace. Give IT the code; the steps are the same as in "If Unminute cannot unlock its workspace". |
| The app says the computer is on battery | Plug in, or allow processing on battery in Settings. |
| An update is waiting | Settings > Updates lists what it is waiting for. |
| Settings says some settings are on their defaults | A saved setting could not be used: the settings file was damaged, or a newer version of Unminute saved a value this one does not know (after going back to an earlier version). Check the settings it names. A newer version's value you leave alone is kept and comes back when you update again; one you set again here replaces it. A settings file that could not be read at all is kept aside as `settings.unreadable.json` the first time a setting is saved. |
| Settings says your organisation's policy has a value Unminute does not recognise | Your IT team set a policy value whose name Unminute does not know, such as a misspelling, a trailing space (shown as `\x20`) or a letter from another alphabet that looks the same (shown as a code such as `\u043e`). It turns nothing on or off. The line is near the top of Settings, under its heading: send the names it shows to your IT team so they can check them against [Managed settings (policy)](PACKAGING.md#managed-settings-policy). It goes once they correct them. Copy diagnostics gives only how many there are. |
| A message says Unminute found damage in its workspace database, or that it cannot open its workspace | See [If Unminute finds damage](#if-unminute-finds-damage) below. |
| A message says Unminute's workspace folder is redirected into OneDrive or to a network drive | Ask your IT team. The workspace must stay on this computer, outside synced folders, so Unminute does not open it there. IT may move only Unminute's models folder (see [What the package contains](PACKAGING.md#what-the-package-contains)). Recordings in OneDrive are fine: they still import and can be watched. |
| A message says Unminute's workspace folder is linked to a folder that cannot be reached | Ask your IT team. `%LOCALAPPDATA%\Unminute`, or its `workspace` folder, is a junction or link to a folder that has been removed or is on a drive that is not connected. Unminute does not create a workspace in its place. IT can restore the folder (or reconnect its drive), and Unminute opens it as before. Or IT can remove the link: Unminute then starts a new, empty workspace in the usual place. If the link removed is `%LOCALAPPDATA%\Unminute` itself, its models folder was behind it too, so the models must be downloaded again. Meetings in the old folder come back only by restoring that folder and the link, which then takes the place of the new workspace and anything in it. |
| A message says "Something went wrong (code U-…)", or the app closed by itself | Open **Help and shortcuts**, select **Copy diagnostics**, and paste them into your support request with the code. They hold versions, settings, counts and error locations in the app's code, never meeting content, names or folders. |

For IT support:

- `runtime\python.exe -I -B -m workspace --self-test` in the installed version folder imports every dependency, confirms the network block, checks that the speaker model loader refuses a model file that would run code (a test file made in memory) and that Windows can protect and unlock a key for this account (`dpapi round trip`). It does not check your models: use Settings > Manage downloads for those.
- `--check-decoder`, run as the signed-in user, checks that recordings can be decoded in their sandbox, and if not, which step failed (see [IT_DEPLOYMENT.md](IT_DEPLOYMENT.md#protected-decoder)). It uses a second of synthetic silence, never a recording.
- `--status` prints counts and states only (meetings, holds, pending cleanup, the key's state at the last start), never content.
- `--health` prints a one-line health report for device management (see [PACKAGING.md](PACKAGING.md)).
- `--verify-audit` checks the log in [What Unminute records about your work](#what-unminute-records-about-your-work), and with `--event-log` compares it with its Windows event log copy. Run it as the signed-in user (see [IT_DEPLOYMENT.md](IT_DEPLOYMENT.md#audit-log)).
- The app keeps small content-free logs in `%LOCALAPPDATA%\Unminute\workspace\logs`. **Copy diagnostics** in Help copies their newest records with versions and settings; ask for that rather than the files.

Deployment, detection and signing are covered in [PACKAGING.md](PACKAGING.md). [IT_DEPLOYMENT.md](IT_DEPLOYMENT.md) brings together what IT needs: install modes, managed policy, health monitoring, updates, offboarding and incidents.

## If Unminute cannot unlock its workspace

Unminute encrypts the meetings in its workspace with a key that Windows keeps for your account on this computer. If Windows will not unlock that key, Unminute opens locked and shows only a screen headed **Unminute is locked**. It says in two sentences what happened and that your meetings are still on this computer, with nothing deleted. It shows the codes your IT team needs and IT's steps, and has three buttons: **Copy details for IT**, **How to recover** (opens this guide in your browser) and **Close Unminute**. It shows no meeting, and nothing on it changes until you open Unminute again. While it is locked, Unminute does not read your meetings, change your meetings or settings (it only records the problem in its logs), make a new key over it or show anything unencrypted, and processing, imports, recording and cleanup wait. Your meetings are kept as they were.

![The locked screen: what happened, the codes for IT, three buttons and IT's steps (sample codes)](screenshots/workspace-locked.png)

To recover:

1. Select **Close Unminute**, sign out of Windows and back in, then open Unminute again. If Windows can unlock the key by then, everything carries on, including any cleanup you had confirmed.
2. If it is still locked, select **Copy details for IT** and paste the details into your support request. They hold no meeting content.

Windows can refuse when the workspace was made by another Windows account or on another computer, after an administrator reset your password without the old one, or when your Windows profile is damaged. Settings, the model downloads and the Hugging Face token are not affected.

For IT support:

1. Ask the user for **Copy details for IT** from the locked screen (the same text as Help > **Copy diagnostics**). Its "Key" line gives the reason, the Windows error number and a code, and it shows the number of active holds and of meetings whose cleanup was confirmed but not finished. The record with that code, in `%LOCALAPPDATA%\Unminute\workspace\logs\app.log`, holds the same reason and number only.
2. `runtime\python.exe -m workspace --status` shows `"keys": "locked"` with `lock_reason` and `lock_code`, and `--health` reports `"workspace": "locked"`. Both read what the app recorded at its last start and never try the key. The installer's check (`--gate`) still works: it reads counts only.
3. Whether Windows can still unlock the key (for example after a password reset) depends on how the laptop and account are set up, which is still open for firm-wide rollout (sitting 3, DEC-108). If it cannot, the meetings in this workspace cannot be read by anyone. Rename the workspace folder (as in step 3 of [If Unminute finds damage](#if-unminute-finds-damage)) so Unminute can start a new one. The renamed folder still holds every meeting, including those confirmed for cleanup that did not finish, and they become readable again if Windows later unlocks the key. Delete the renamed folder once no hold applies to anything in it. The new workspace starts with the built-in handoff templates.

The locked screen gives IT the sign-out step above and steps 1 and 3 in short.

If Windows cannot set up a key for a new workspace at all, Unminute says so with the Windows error number and a code, and closes; nothing is created.

## If Unminute finds damage

If Unminute last closed unexpectedly (a crash, a power cut, or ending it from Task Manager's **Details** tab), it checks its workspace database before it opens the workspace at the next start. If it finds damage, it shows a message with a code and holds processing, imports, cleanup and its own upkeep, so as little as possible is written to the damaged database. You can still read, copy and hand off meetings, and changes you make (edits, names, confirmations) are still saved. **How to recover** in the message opens this section. While the damage stays, the check runs again at every start and the hold comes back. If the damage is so bad that the workspace cannot open at all, Unminute says so, with a code, and closes.

What to do:

1. Hand off anything you need now: open each meeting you still need and copy its text.
2. Tell your IT team, with the code from the message.
3. Select **Continue anyway** only if IT agrees, or if you must carry on working. Processing and cleanup then write to the damaged database, which can make the damage worse, and cleanup relies on hold records that may be damaged. Unminute never removes an import that looks unfinished in that run: damaged records can make a finished meeting look unfinished.

For IT support (there are no backups, by design):

1. Ask the user to hand off what they need, then close Unminute. Check that no Unminute processes are left in Task Manager before going on.
2. Run `runtime\python.exe -m workspace --status` in the installed version folder. It shows `"integrity": "failed"` (or `"readable": false` if the database cannot be read at all), the number of active holds, `pending_cleanup` and `recordings`. The holds and cleanup counts come from the damaged database and may be wrong: a hold can be missing from them. `recordings` counts recording folders on disk, including any the user discarded that are waiting to be removed.
3. Rename the workspace folder `%LOCALAPPDATA%\Unminute\workspace` (for example to `workspace-damaged`). Leave it in the user's profile on this computer: it holds meeting content, so never copy it to a share or another computer, and never email or upload it.
4. Start Unminute. It creates a new, empty workspace. Models and the Hugging Face token are kept, but guided setup, settings, handoff templates and watched folders start again.
5. Tell the user what did not happen: cleanup they confirmed in the old workspace (`pending_cleanup`) has not run, so audio, transcripts or originals in watched folders they asked to delete may still be there. `recordings` counts recordings that never became meetings; their audio is in the renamed folder's `recordings` folder.
6. Before deleting the renamed folder, check with whoever manages holds in your organisation, whatever `--status` showed: hold records in a damaged database can be lost, and holds never expire. Delete it once nothing in it is needed.

To get meetings back that were not handed off, SQLite's own recovery tool can sometimes rebuild a damaged database. It is not part of Unminute, and SQLite warns that a recovered database is usually defective: some content can be lost, altered, or come back after it was deleted (see SQLite's guide, [Recovering data from a corrupt SQLite database](https://sqlite.org/recovery.html)). Work only on a copy kept in the same profile, and delete the copy and the SQL text the tool writes when you are done: both hold meeting content. Ask the Unminute maintainers before putting a recovered database back in place: this has not been tested with an Unminute workspace.

## Supported configuration

These configurations have been tested:

- **Windows:** 64-bit Windows 11 on an x64 processor, CPU processing (Quiet and Faster), with the Edge WebView2 Runtime.
- **Hardware:** the minimum is 4 processor cores and 8 GB of memory, and 8 cores and 16 GB are recommended. So far it has only been tested on a faster laptop (#28).
- **Speech models:** Parakeet v2 (recommended) was tested in the workspace. Whisper large-v3 turbo and Whisper large-v3 were tested in the workspace on 20 October 2026, on the processor and on an NVIDIA graphics card, with public meeting recordings. Parakeet v3 was tested only in the retired source app's engine, where it dropped speech on some clips.
- **Speaker identification:** pyannote community-1.
- **Graphics card:** one NVIDIA laptop card, an RTX 500 Ada with 4 GB. Speaker identification on it was tested with synthetic audio (14 October 2026) and a public meeting recording (17 and 19 October 2026), and Whisper large-v3 turbo and Whisper large-v3 with public meeting recordings (20 October 2026). Other NVIDIA cards are untested.

**Graphics card (optional).** On a computer with an NVIDIA card, Settings > Manage downloads offers two components. You can download either or both:

- **"Graphics card acceleration"** speeds up speaker identification. It is a one-time 2 GB download of the CUDA build of PyTorch from the PyTorch download site.
- **"Graphics card for Whisper"** runs Whisper large-v3 turbo and Whisper large-v3 on the card. It is a one-time 0.57 GB download of NVIDIA's cuBLAS library, from NVIDIA's release on PyPI (files.pythonhosted.org). Parakeet stays on the processor: on the card it was slower.

Each is checked against published checksums. Once one is downloaded, turn on Settings > Recording and speakers > "Use the graphics card". When an update of Unminute moves to a newer component, the copy no installed version uses any more is removed by itself, a minute after start-up, to free the disk space (each copy can take a few gigabytes); only when this is your only Unminute install.

- **When it is used:** only in Faster mode.
- **What it needs:** an NVIDIA driver from version 580. For Whisper, the card must also run float16 (compute capability 7.0 or later, from 2017's Volta and later cards); an older card leaves Whisper on the processor. Nothing else is installed on the computer and drivers are never changed.
- **If the card cannot be used** (an old driver or card, too little graphics memory or a damaged component), that work runs on the processor instead, and the meeting says so. A transcript already part-done carries on on the processor with the same model; nothing finished is lost.
- **Large-v3 on the card can give slightly different text** from large-v3 on the processor. On the card it runs at int8_float16 to fit in the card's memory. On a 39-minute public meeting (AMI ES2004c), 11.8% of words differed, and the word error rate was 21.76% on the card in one direct run and 20.02% through the app, against 19.75% on the processor. Turbo was within 0.3 points on the same meeting. Large-v3 can also give slightly different text if a recording is transcribed again, when part of it needs a second attempt; on the public meetings tested, repeat runs on the card gave identical text.
- **Each meeting shows** whether speaker identification ran on the graphics card, and its **Versions** tab shows where each transcript was made and at what precision (for example "Graphics card, float16" or "Processor, int8").

Detecting a graphics card does not enable anything on its own.

See [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md) for what is verified for a release and what still needs people or hardware.

For how the workspace is built, see [WORKSPACE_DESIGN.md](WORKSPACE_DESIGN.md). The original product plan and coding sequence are kept for history, no longer maintained: [WORKSPACE_PLAN.md](history/WORKSPACE_PLAN.md) and [IMPLEMENTATION_PLAN.md](history/IMPLEMENTATION_PLAN.md).
