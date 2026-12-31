@echo off
REM ساخت نسخه اندروید ویجتول (APK) — ویندوز
REM پیش‌نیاز: Node.js، جاوا ۱۷، Android SDK — راحت‌ترین راه: نصب Android Studio
cd /d %~dp0
if not exist node_modules call npm install
call npx cap sync android
cd android
call gradlew.bat assembleDebug
copy /Y app\build\outputs\apk\debug\app-debug.apk ..\widgetool-android-debug.apk
echo.
echo ✅ تموم شد! فایل APK اینجاست:
echo    widgetool\widgetool-android-debug.apk
pause
