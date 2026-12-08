@echo off
setlocal
cd /d "%~dp0"
set "PYTHON=python"
if exist "%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe" (
  set "PYTHON=%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe"
)
"%PYTHON%" -m unittest discover -s tests -v
set "RESULT=%errorlevel%"
echo.
echo Press any key to close this window.
pause >nul
exit /b %RESULT%
