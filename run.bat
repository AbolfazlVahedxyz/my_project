@echo off
rem LinguaMaster launcher: double-click this file to run the app.
cd /d "%~dp0"
rem Prefer Python 3.12 when available (all OCR wheels exist for it;
rem on 3.15 pyclipper would need a C++ compiler). Fall back to py.
set "PYEXE=py"
py -3.12 --version >nul 2>&1 && set "PYEXE=py -3.12"
%PYEXE% -m linguamaster %*
if errorlevel 1 (
  echo.
  echo LinguaMaster exited with an error.
  echo Please screenshot this window (including the text above) and send it to the developer.
  pause
)
