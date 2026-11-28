@echo off
rem Double-click to check your current stage, or run "check 3" in a terminal.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0check.ps1" %*
