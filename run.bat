@echo off
setlocal
cd /d "%~dp0"
set "PYTHON=python"
if exist "%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe" (
  set "PYTHON=%USERPROFILE%\AppData\Local\Programs\Python\Python312\python.exe"
)
if "%~1"=="" goto interactive
"%PYTHON%" -m src.cli %*
exit /b %errorlevel%

:interactive
echo Enter the source YAML path [examples\specification.yaml]:
set "SOURCE="
set /p "SOURCE=> "
if not defined SOURCE set "SOURCE=examples\specification.yaml"
set "SOURCE=%SOURCE:"=%"
echo Enter the binary output path [output.bin]:
set "OUTPUT="
set /p "OUTPUT=> "
if not defined OUTPUT set "OUTPUT=output.bin"
set "OUTPUT=%OUTPUT:"=%"
"%PYTHON%" -m src.cli "%SOURCE%" "%OUTPUT%" --test
set "RESULT=%errorlevel%"
echo.
if "%RESULT%"=="0" (
  echo Binary file: "%OUTPUT%"
) else (
  echo Assembly failed with exit code %RESULT%.
)
echo Press any key to close this window.
pause >nul
exit /b %RESULT%
