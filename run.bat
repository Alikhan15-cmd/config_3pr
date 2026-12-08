@echo off
setlocal
cd /d "%~dp0"
if exist "%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe" (
  "%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe" -m src.cli %*
) else (
  python -m src.cli %*
)
