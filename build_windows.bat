@echo off
setlocal
cd /d %~dp0

echo Creating virtual environment...
if not exist .venv (
    py -3.11 -m venv .venv || python -m venv .venv
)
call .venv\Scripts\activate

echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller

echo Running built-in self-test...
python -m linguamaster --self-test || echo WARNING: self-test reported a problem, continuing build.

echo Building LinguaMaster.exe with PyInstaller...
pyinstaller --noconfirm LinguaMaster.spec

echo.
echo Build finished: dist\LinguaMaster\LinguaMaster.exe
pause
