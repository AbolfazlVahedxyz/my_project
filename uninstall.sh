#!/usr/bin/env bash
# حذف کامل Xray و کانفیگ‌ها
set -euo pipefail

[[ $EUID -eq 0 ]] || { echo "با root اجرا کن: sudo bash uninstall.sh"; exit 1; }

echo "[*] توقف سرویس Xray..."
systemctl stop xray 2>/dev/null || true
systemctl disable xray 2>/dev/null || true

echo "[*] حذف Xray با نصاب رسمی..."
bash -c "$(curl -L https://github.com/XTLS/Xray-install/raw/main/install-release.sh)" @ remove --purge || true

rm -f /root/xray-reality-client.txt
rm -f /usr/local/etc/xray/config.json.bak.*

echo "[✓] حذف شد. (بکاپ‌های config.json.bak در /usr/local/etc/xray/ مونده اگه لازم داشتی)"
