#!/usr/bin/env bash
# ============================================================
#  VPN شخصی ایران — VLESS + REALITY + XTLS Vision
#  نصب یک‌کلیکی روی Ubuntu 22.04/24.04 و Debian 11/12
#
#  استفاده:
#    sudo bash install.sh                # نصب با مقادیر پیش‌فرض
#    sudo bash install.sh show           # نمایش لینک ذخیره‌شده
#    sudo REALITY_SNI=www.bing.com XRAY_PORT=443 bash install.sh
# ============================================================
set -euo pipefail

# ---------- تنظیمات (قابل تغییر با متغیر محیطی) ----------
REALITY_SNI="${REALITY_SNI:-www.microsoft.com}"
XRAY_PORT="${XRAY_PORT:-443}"
XRAY_HOST="${XRAY_HOST:-}"            # فقط اگه پشت NAT هستی
REMARK="${REMARK:-MyVPN-Iran}"
CONFIG_PATH="/usr/local/etc/xray/config.json"
CLIENT_FILE="/root/xray-reality-client.txt"

RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; NC='\033[0m'
info()  { echo -e "${GREEN}[*]${NC} $*"; }
warn()  { echo -e "${YELLOW}[!]${NC} $*"; }
die()   { echo -e "${RED}[x]${NC} $*" >&2; exit 1; }

# ---------- نمایش لینک ذخیره‌شده ----------
if [[ "${1:-}" == "show" ]]; then
    [[ -f "$CLIENT_FILE" ]] || die "هنوز نصب نشده — اول: sudo bash install.sh"
    cat "$CLIENT_FILE"
    exit 0
fi

# ---------- بررسی پیش‌نیازها ----------
[[ $EUID -eq 0 ]] || die "باید با root اجرا بشه: sudo bash install.sh"
[[ -f /etc/os-release ]] || die "سیستم‌عامل شناسایی نشد"
. /etc/os-release
case "$ID" in
    ubuntu|debian) info "سیستم‌عامل: $PRETTY_NAME" ;;
    *) warn "این اسکریپت برای Ubuntu/Debian تست شده — ادامه می‌دم..." ;;
esac

command -v curl >/dev/null || { apt-get update -y && apt-get install -y curl; }
command -v openssl >/dev/null || { apt-get update -y && apt-get install -y openssl; }

# ---------- نصب Xray با نصاب رسمی XTLS ----------
info "نصب/به‌روزرسانی Xray-core..."
bash -c "$(curl -L https://github.com/XTLS/Xray-install/raw/main/install-release.sh)" @ install
command -v xray >/dev/null || die "نصب Xray ناموفق بود"

# ---------- تولید کلیدها ----------
info "تولید UUID و کلید REALITY..."
UUID="$(xray uuid)"
KEYPAIR="$(xray x25519)"
PRIVATE_KEY="$(echo "$KEYPAIR" | grep -iE 'PrivateKey|Private key' | awk '{print $NF}')"
PUBLIC_KEY="$(echo "$KEYPAIR"  | grep -iE 'PublicKey|Public key'  | awk '{print $NF}')"
[[ -n "$PRIVATE_KEY" && -n "$PUBLIC_KEY" ]] || die "تولید کلید ناموفق بود:\n$KEYPAIR"
SHORT_ID="$(openssl rand -hex 8)"

# ---------- IP عمومی سرور ----------
if [[ -n "$XRAY_HOST" ]]; then
    SERVER_IP="$XRAY_HOST"
else
    SERVER_IP="$(curl -fsS --max-time 10 https://api.ipify.org 2>/dev/null || curl -fsS --max-time 10 https://ifconfig.me 2>/dev/null || echo "YOUR_SERVER_IP")"
fi

# ---------- بررسی SNI (باید TLS 1.3 + HTTP/2 داشته باشه) ----------
info "بررسی SNI: $REALITY_SNI ..."
if ! echo | openssl s_client -connect "$REALITY_SNI:443" -servername "$REALITY_SNI" -tls1_3 2>/dev/null | grep -q "Verify return code: 0"; then
    warn "SNI انتخابی ممکنه TLS 1.3 نداشته باشه — پیشنهاد: www.microsoft.com یا www.bing.com"
fi

# ---------- نوشتن کانفیگ ----------
info "نوشتن کانفیگ در $CONFIG_PATH ..."
mkdir -p "$(dirname "$CONFIG_PATH")"
[[ -f "$CONFIG_PATH" ]] && cp "$CONFIG_PATH" "${CONFIG_PATH}.bak.$(date +%s)" && info "بکاپ از کانفیگ قبلی گرفته شد"

cat > "$CONFIG_PATH" <<EOF
{
  "log": { "loglevel": "warning" },
  "inbounds": [
    {
      "listen": "0.0.0.0",
      "port": ${XRAY_PORT},
      "protocol": "vless",
      "settings": {
        "clients": [
          { "id": "${UUID}", "flow": "xtls-rprx-vision" }
        ],
        "decryption": "none"
      },
      "streamSettings": {
        "network": "tcp",
        "security": "reality",
        "realitySettings": {
          "show": false,
          "dest": "${REALITY_SNI}:443",
          "xver": 0,
          "serverNames": ["${REALITY_SNI}"],
          "privateKey": "${PRIVATE_KEY}",
          "minClientVer": "",
          "maxClientVer": "",
          "maxTimeDiff": 0,
          "shortIds": ["${SHORT_ID}"]
        }
      },
      "sniffing": {
        "enabled": true,
        "destOverride": ["http", "tls", "quic"]
      }
    }
  ],
  "outbounds": [
    { "protocol": "freedom", "tag": "direct" },
    { "protocol": "blackhole", "tag": "blocked" }
  ],
  "routing": {
    "rules": [
      { "type": "field", "ip": ["geoip:private"], "outboundTag": "blocked" }
    ]
  }
}
EOF

# ---------- تست و راه‌اندازی ----------
info "تست کانفیگ..."
xray run -test -config "$CONFIG_PATH" || die "کانفیگ نامعتبره — Xray بالا نیومد"
systemctl enable --now xray
systemctl restart xray
sleep 2
systemctl is-active --quiet xray || die "سرویس Xray بالا نیومد — journalctl -u xray -n 50"

# ---------- BBR برای سرعت بیشتر ----------
if sysctl net.ipv4.tcp_available_congestion_control 2>/dev/null | grep -qw bbr; then
    grep -q "tcp_congestion_control=bbr" /etc/sysctl.conf 2>/dev/null || \
        echo -e "net.core.default_qdisc=fq\nnet.ipv4.tcp_congestion_control=bbr" >> /etc/sysctl.conf
    sysctl -p >/dev/null 2>&1 || true
    info "BBR فعال شد"
fi

# ---------- فایروال (فقط اگه ufw فعاله — SSH دست نمی‌خوره) ----------
if command -v ufw >/dev/null && ufw status 2>/dev/null | grep -q "^Status: active"; then
    ufw allow "${XRAY_PORT}/tcp" comment "Xray REALITY" >/dev/null
    info "پورت ${XRAY_PORT} در ufw باز شد"
else
    warn "ufw فعال نیست — مطمئن شو پورت ${XRAY_PORT} در فایروال VPS (پنل ارائه‌دهنده) بازه"
fi

# ---------- ساخت لینک vless ----------
VLESS_LINK="vless://${UUID}@${SERVER_IP}:${XRAY_PORT}?encryption=none&flow=xtls-rprx-vision&security=reality&sni=${REALITY_SNI}&fp=chrome&pbk=${PUBLIC_KEY}&sid=${SHORT_ID}&type=tcp#${REMARK}"

{
    echo "=== VPN شما آماده است ==="
    echo "Server : ${SERVER_IP}:${XRAY_PORT}"
    echo "SNI    : ${REALITY_SNI}"
    echo "UUID   : ${UUID}"
    echo "PBK    : ${PUBLIC_KEY}"
    echo "SID    : ${SHORT_ID}"
    echo ""
    echo "$VLESS_LINK"
} > "$CLIENT_FILE"
chmod 600 "$CLIENT_FILE"

echo ""
echo -e "${GREEN}════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  ✅ VPN آماده است! لینک زیر را کپی کن:${NC}"
echo -e "${GREEN}════════════════════════════════════════════════${NC}"
echo ""
echo -e "${YELLOW}${VLESS_LINK}${NC}"
echo ""
info "لینک در $CLIENT_FILE ذخیره شد — برای نمایش دوباره: sudo bash install.sh show"

# ---------- QR Code (اگه qrencode نصب باشه) ----------
if command -v qrencode >/dev/null; then
    echo ""
    qrencode -t ansi256 "$VLESS_LINK" 2>/dev/null || true
else
    info "برای دیدن QR Code: apt install qrencode"
fi

echo ""
info "تست سریع: بعد از وصل شدن برو https://dnsleaktest.com — نباید DNS ایرانی ببینی"
