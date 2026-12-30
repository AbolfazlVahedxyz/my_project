@echo off
rem LinguaMaster one-time dependency installer: double-click to run.
cd /d "%~dp0"
set "PYEXE=py"
py -3.12 --version >nul 2>&1 && set "PYEXE=py -3.12"
echo Installing LinguaMaster dependencies with %PYEXE% (one time only, needs internet)...
%PYEXE% -m pip install -r requirements.txt --retries 10 --timeout 60
if errorlevel 1 (
  echo.
  echo Installation FAILED. Screenshot this window and send it to the developer.
  echo Tip: on Python 3.15 the pyclipper package must compile from source
  echo and usually fails without Microsoft C++ Build Tools. Installing
  echo Python 3.12 from python.org fixes this (everything has wheels).
) else (
  echo.
  echo Installation DONE. Close this window and double-click run.bat to start.
)
pause
