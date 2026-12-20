@echo off
rem Install Unminute for this Windows user (no administrator rights needed).
rem Windows PowerShell by its full path under the Windows folder, not a bare name,
rem which is looked up in the current folder and on PATH.
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" %*
if errorlevel 1 pause
