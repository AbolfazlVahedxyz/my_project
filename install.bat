@echo off
rem LinguaMaster one-time installer: dependencies + OCR check
rem + automatic download of the natural local Piper voice model.
cd /d "%~dp0"
rem The OCR stack (onnxruntime / pyclipper) has wheels only up to
rem Python 3.12. Prefer 3.12, then 3.11; refuse 3.13+ fast.
set "PYEXE=py"
py -3.12 --version >nul 2>&1 && set "PYEXE=py -3.12"
if "%PYEXE%"=="py" (py -3.11 --version >nul 2>&1 && set "PYEXE=py -3.11")
%PYEXE% --version >nul 2>&1 || goto NO_PYTHON
for /f "tokens=2" %%v in ('%PYEXE% --version 2^>nul') do set PYVER=%%v
for /f "tokens=1,2 delims=." %%a in ("%PYVER%") do (set PYMAJ=%%a& set PYMIN=%%b)
if not defined PYMIN goto NO_PYTHON
if %PYMIN% GEQ 13 goto NEED312
echo Using interpreter:
%PYEXE% --version
echo Installing LinguaMaster dependencies (one time only, needs internet)...
%PYEXE% -m pip install -r requirements.txt --retries 10 --timeout 60
if not errorlevel 1 goto VERIFY
echo.
echo First attempt failed -- on flaky connections this is usually ONE
echo corrupted cache file from a dropped download. Purging the large
echo cache entries and retrying once (everything else stays cached)...
%PYEXE% -m pip cache remove "pymupdf*" >nul 2>&1
%PYEXE% -m pip cache remove "numpy*" >nul 2>&1
%PYEXE% -m pip cache remove "onnxruntime*" >nul 2>&1
%PYEXE% -m pip cache remove "opencv-python*" >nul 2>&1
%PYEXE% -m pip install -r requirements.txt --retries 10 --timeout 60
if errorlevel 1 goto FAIL
:VERIFY
echo.
echo Verifying the OCR engine can actually start...
%PYEXE% -c "import rapidocr_onnxruntime, onnxruntime, cv2; print('OCR engine OK')"
if errorlevel 1 goto FAIL
echo Verifying the Piper natural voice engine...
%PYEXE% -c "import importlib.util as u; assert u.find_spec('piper_tts') or u.find_spec('piper'), 'piper-tts missing'; print('Piper voice engine OK')"
if errorlevel 1 goto FAIL
echo.
echo Downloading the natural local voice (Piper en_US-hfc_female, one time, ~63 MB)...
set "VOICE_URL=https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US"
set "HFC_URL=%VOICE_URL%/hfc_female/medium"
set "AMY_URL=%VOICE_URL%/amy/medium"
if not exist voices mkdir voices
rem A truncated download must never block re-download: drop undersized files first.
if exist "voices\en_US-hfc_female-medium.onnx" for %%F in ("voices\en_US-hfc_female-medium.onnx") do if %%~zF LSS 60000000 del "voices\en_US-hfc_female-medium.onnx"
if exist "voices\en_US-hfc_female-medium.onnx.json" for %%F in ("voices\en_US-hfc_female-medium.onnx.json") do if %%~zF LSS 1000 del "voices\en_US-hfc_female-medium.onnx.json"
if exist "voices\en_US-amy-medium.onnx" for %%F in ("voices\en_US-amy-medium.onnx") do if %%~zF LSS 60000000 del "voices\en_US-amy-medium.onnx"
if exist "voices\en_US-amy-medium.onnx.json" for %%F in ("voices\en_US-amy-medium.onnx.json") do if %%~zF LSS 1000 del "voices\en_US-amy-medium.onnx.json"
if not exist "voices\en_US-hfc_female-medium.onnx" (
  curl -k -L --fail --retry 3 --retry-all-errors --progress-bar -o "voices\en_US-hfc_female-medium.onnx" "%HFC_URL%/en_US-hfc_female-medium.onnx" || powershell -NoProfile -Command "[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -UseBasicParsing -Uri $env:HFC_URL/en_US-hfc_female-medium.onnx -OutFile voices\en_US-hfc_female-medium.onnx"
)
if not exist "voices\en_US-hfc_female-medium.onnx.json" (
  curl -k -L --fail --retry 3 --retry-all-errors --progress-bar -o "voices\en_US-hfc_female-medium.onnx.json" "%HFC_URL%/en_US-hfc_female-medium.onnx.json" || powershell -NoProfile -Command "[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -UseBasicParsing -Uri $env:HFC_URL/en_US-hfc_female-medium.onnx.json -OutFile voices\en_US-hfc_female-medium.onnx.json"
)
rem Fallback voice: downloaded only when the primary voice is unavailable.
if exist "voices\en_US-hfc_female-medium.onnx" if exist "voices\en_US-hfc_female-medium.onnx.json" goto VOICE_OK
echo Primary voice download incomplete - downloading the fallback voice (amy-medium)...
if not exist "voices\en_US-amy-medium.onnx" (
  curl -k -L --fail --retry 3 --retry-all-errors --progress-bar -o "voices\en_US-amy-medium.onnx" "%AMY_URL%/en_US-amy-medium.onnx" || powershell -NoProfile -Command "[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -UseBasicParsing -Uri $env:AMY_URL/en_US-amy-medium.onnx -OutFile voices\en_US-amy-medium.onnx"
)
if not exist "voices\en_US-amy-medium.onnx.json" (
  curl -k -L --fail --retry 3 --retry-all-errors --progress-bar -o "voices\en_US-amy-medium.onnx.json" "%AMY_URL%/en_US-amy-medium.onnx.json" || powershell -NoProfile -Command "[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -UseBasicParsing -Uri $env:AMY_URL/en_US-amy-medium.onnx.json -OutFile voices\en_US-amy-medium.onnx.json"
)
if exist "voices\en_US-amy-medium.onnx" if exist "voices\en_US-amy-medium.onnx.json" goto VOICE_OK
echo WARNING: voice download failed (check the internet connection and run install.bat again).
echo Manual alternative: the files and links are in voices\README.txt
goto VOICE_DONE
:VOICE_OK
echo Natural local voice downloaded into voices\ (fully offline from now on).
:VOICE_DONE
echo Verifying the voice model can actually load...
if exist "voices\en_US-hfc_female-medium.onnx" %PYEXE% -c "from linguamaster.core.speech import _import_piper_voice_cls; _import_piper_voice_cls().load('voices/en_US-hfc_female-medium.onnx'); print('Piper voice model OK (hfc_female)')"
if errorlevel 1 if exist "voices\en_US-amy-medium.onnx" %PYEXE% -c "from linguamaster.core.speech import _import_piper_voice_cls; _import_piper_voice_cls().load('voices/en_US-amy-medium.onnx'); print('Piper voice model OK (amy fallback)')"
if errorlevel 1 echo WARNING: the voice model could not be loaded - delete the files in the voices folder and run install.bat again, then screenshot this window for the developer.
echo.
echo Downloading the optional KittenTTS voice (smallest highly-starred local TTS, best effort)...
if not exist voices\kitten mkdir voices\kitten
if not exist "voices\kitten\kitten_tts_nano_v0_1.onnx" curl -k -L --fail --retry 3 --retry-all-errors -o "voices\kitten\kitten_tts_nano_v0_1.onnx" "https://huggingface.co/KittenML/kitten-tts-nano-0.1/resolve/main/kitten_tts_nano_v0_1.onnx"
if not exist "voices\kitten\voices.npz" curl -k -L --fail --retry 3 --retry-all-errors -o "voices\kitten\voices.npz" "https://huggingface.co/KittenML/kitten-tts-nano-0.1/resolve/main/voices.npz"
echo KittenTTS voice ready if downloaded (choose it in Settings; default stays the measured-best Piper voice).
echo.
echo Installation DONE. Close this window and double-click run.bat to start.
pause
exit /b 0
:NEED312
echo ============================================================
echo  Python %PYVER% is too new for the OCR libraries:
echo  onnxruntime and pyclipper have no builds for Python 3.13+.
echo  Install Python 3.12 from https://www.python.org/downloads/
echo  Direct installer link:
echo  https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe
echo  (choose a 3.12.x Windows installer, 64-bit), then run
echo  install.bat again. Your Python 3.15 can stay installed.
echo ============================================================
pause
exit /b 1
:NO_PYTHON
echo ERROR: Python was not found.
echo Install Python 3.12 from https://www.python.org/downloads/
echo and make sure the py launcher option is enabled, then retry.
pause
exit /b 1
:FAIL
echo.
echo Installation FAILED (see the error above).
echo Screenshot this whole window and send it to the developer.
echo If the network timed out, just run install.bat again;
echo pip resumes from its cache.
pause
exit /b 1
