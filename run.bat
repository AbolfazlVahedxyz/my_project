@echo off
rem LinguaMaster launcher: double-click this file to run the app.
cd /d "%~dp0"
py -m linguamaster %*
if errorlevel 1 (
  echo.
  echo LinguaMaster exited with an error.
  echo Please screenshot this window (including the text above) and send it to the developer.
  pause
)
