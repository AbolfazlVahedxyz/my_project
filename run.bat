@echo off
rem LinguaMaster launcher: double-click this file to run the app.
cd /d "%~dp0"
rem Prefer Python 3.12 (3.11 also OK): the OCR wheels exist for those;
rem on 3.15 the OCR engine cannot be installed at all.
set "PYEXE=py"
py -3.12 --version >nul 2>&1 && set "PYEXE=py -3.12"
if "%PYEXE%"=="py" (py -3.11 --version >nul 2>&1 && set "PYEXE=py -3.11")
%PYEXE% -m linguamaster %*
if errorlevel 1 (
  echo.
  echo LinguaMaster exited with an error.
  echo Please screenshot this window (including the text above) and send it to the developer.
  pause
)
