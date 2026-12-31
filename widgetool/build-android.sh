#!/usr/bin/env bash
# بیلد نسخه‌ی اندروید ویجتول (APK قابل نصب) — مک/لینوکس
# پیش‌نیاز: Node.js، جاوا ۱۷ و Android SDK (نصب با Android Studio راحت‌ترین راهه)
set -e
cd "$(dirname "$0")"
[ -d node_modules ] || npm install
npx cap sync android
cd android
chmod +x gradlew
./gradlew assembleDebug
cp app/build/outputs/apk/debug/app-debug.apk ../widgetool-android-debug.apk
echo ""
echo "✅ تموم شد! فایل APK اینجاست:"
echo "   widgetool/widgetool-android-debug.apk"
echo "بفرستش روی گوشی و نصبش کن 📱"
