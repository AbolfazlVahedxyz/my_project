@echo off
chcp 65001 >nul
cd /d %~dp0
echo ============================================================
echo  کانفیگ اختصاصی‌ساز  -  روی خط خودتان داخل ایران اجرا کنید
echo  (اگر VPN دیگری روشن است، خاموشش کنید؛ تست باید از خط
echo   واقعی شما انجام شود تا نتیجه قطعی باشد.)
echo ============================================================
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 personal_agent.py --local --serve %*
) else (
  python personal_agent.py --local --serve %*
)
echo.
echo تمام شد. فایل sub_personal.txt ساخته شد و روی شبکه شما
echo با لینک http://IP...:8765/sub.txt سرو می‌شود.
pause
