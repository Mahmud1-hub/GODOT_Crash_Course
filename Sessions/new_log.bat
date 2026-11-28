@echo off
rem Double-click: creates or reopens today's session log and opens it in Notepad.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0..\tools\session\new_log.ps1"
