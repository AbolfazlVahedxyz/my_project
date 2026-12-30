@echo off
rem LinguaMaster one-time installer: dependencies + OCR engine check.
cd /d "%~dp0"
rem Prefer Python 3.12: on 3.15 the OCR stack has no wheels at all
rem (onnxruntime / pyclipper), so the install cannot succeed there.
set "PYEXE=py"
py -3.12 --version >nul 2>&1 && set "PYEXE=py -3.12"
echo Using interpreter:
%PYEXE% --version
echo Installing LinguaMaster dependencies (one time only, needs internet)...
%PYEXE% -m pip install -r requirements.txt --retries 10 --timeout 60
if errorlevel 1 goto FAIL
echo.
echo Verifying the OCR engine can actually start...
%PYEXE% -c "import rapidocr_onnxruntime, onnxruntime, cv2; print('OCR engine OK')"
if errorlevel 1 goto FAIL
echo.
echo Installation DONE. Close this window and double-click run.bat to start.
pause
exit /b 0
:FAIL
echo.
echo Installation FAILED (see the error above).
echo Screenshot this whole window and send it to the developer.
echo Tips: run "py -0" -- Python 3.12 must be listed. If the network
echo timed out, just run install.bat again; pip resumes from its cache.
pause
exit /b 1
