@echo off
setlocal
cd /d "%~dp0"
set "PYTHON=python"
if exist "%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe" (
  set "PYTHON=%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe"
)
if "%~1"=="" goto demo
"%PYTHON%" -m src.cli %*
exit /b %errorlevel%

:demo
echo Assembling the example program...
"%PYTHON%" -m src.cli "examples\specification.yaml" "output.bin" --test
set "RESULT=%errorlevel%"
echo.
if "%RESULT%"=="0" (
  echo Binary file: %CD%\output.bin
) else (
  echo Assembly failed with exit code %RESULT%.
)
echo Press any key to close this window.
pause >nul
exit /b %RESULT%
