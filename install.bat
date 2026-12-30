@echo off
rem LinguaMaster one-time dependency installer: double-click to run.
cd /d "%~dp0"
echo Installing LinguaMaster dependencies (one time only, needs internet)...
py -m pip install -r requirements.txt
if errorlevel 1 (
  echo.
  echo Installation FAILED. Screenshot this window and send it to the developer.
) else (
  echo.
  echo Installation DONE. Close this window and double-click run.bat to start.
)
pause
