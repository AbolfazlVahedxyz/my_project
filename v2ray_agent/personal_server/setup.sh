#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────
#  سرور اختصاصی Xray — کانفیگ واقعاً مال خودت (کلید تازه، اشتراکی نیست)
#
#  روی یک VPS تازه (Ubuntu/Debian) اجرا کن:
#      sudo bash setup.sh            # نصب + ساخت کلیدها + لینک ساب
#      sudo bash setup.sh rotate     # چرخاندن کلیدها (لینک ثابت می‌ماند)
#      sudo bash setup.sh show       # نمایش لینک فعلی
#      sudo bash setup.sh uninstall  # حذف سرویس‌ها (PURGE=1 کلیدها را هم پاک می‌کند)
#
#  چه می‌سازد:
#      • VLESS + REALITY روی پورت ۴۴۳ (UUID و کلید X25519 تازه)
#      • Shadowsocks-2022 روی پورت ۸۴۴۳ (رمز تازه)
#      • فایل ساب روی پورت ۸۰۸۰:  http://SERVER_IP:8080/sub.txt
#        این لینک با چرخاندن کلیدها ثابت می‌ماند؛ فقط Update بزن.
#
#  متغیرهای محیطی (اختیاری):
#      DEST=www.bing.com        سایتی که Reality جلوی آن پنهان می‌شود
#                               (باید در ایران بلاک نباشد و TLS1.3+h2 داشته باشد)
#      SERVER_IP=1.2.3.4        آی‌پی عمومی سرور (پیش‌فرض: تشخیص خودکار)
#      REALITY_PORT=443  SS_PORT=8443  SUB_PORT=8080
#      DRY_RUN=1                فقط فایل‌ها را بساز (بدون نصب سرویس/فایروال)
#      DEST=auto                بهترین سایت برای پنهان‌شدن Reality را خودش پیدا کند
# ─────────────────────────────────────────────────────────────────────
set -euo pipefail

: "${STATE_DIR:=/opt/personal-xray}"
: "${SUB_DIR:=/var/lib/personal-sub}"
: "${DEST:=www.bing.com}"
: "${REALITY_PORT:=443}"
: "${SS_PORT:=8443}"
: "${SUB_PORT:=8080}"
: "${DRY_RUN:=0}"

CONFIG_FILE="$STATE_DIR/config.json"
CRED_FILE="$STATE_DIR/credentials.env"
SUB_FILE="$SUB_DIR/sub.txt"

log() { printf '[setup] %s\n' "$*"; }
die() { printf '[setup] ERROR: %s\n' "$*" >&2; exit 1; }

xray_bin() {
    if [[ -n "${XRAY_BIN:-}" && -x "${XRAY_BIN}" ]]; then
        echo "$XRAY_BIN"
    elif [[ -x "$STATE_DIR/xray" ]]; then
        echo "$STATE_DIR/xray"
    elif command -v xray >/dev/null 2>&1; then
        command -v xray
    else
        echo ""
    fi
}

install_deps() {
    if [[ "$DRY_RUN" == "1" ]]; then
        log "DRY_RUN: رد کردن نصب بسته‌ها"
        return 0
    fi
    if command -v apt-get >/dev/null 2>&1; then
        apt-get update -qq
        DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
            curl unzip openssl python3 >/dev/null
    fi
}

install_xray() {
    local bin
    bin="$(xray_bin)"
    if [[ -n "$bin" ]]; then
        log "xray موجود است: $bin ($("$bin" version 2>/dev/null | head -n1))"
        echo "$bin" > "$STATE_DIR/xray.path"
        return 0
    fi
    mkdir -p "$STATE_DIR"
    local tag url
    for tag in v25.9.11 v25.3.6 v26.12.22; do
        url="https://github.com/XTLS/Xray-core/releases/download/${tag}/Xray-linux-64.zip"
        log "دانلود xray-core $tag ..."
        if curl -fsSL --retry 3 --max-time 300 -o "$STATE_DIR/xray.zip" "$url"; then
            if command -v unzip >/dev/null 2>&1; then
                unzip -o -j "$STATE_DIR/xray.zip" xray -d "$STATE_DIR" >/dev/null
            else
                python3 - "$STATE_DIR/xray.zip" "$STATE_DIR" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    for name in z.namelist():
        if name.rsplit("/", 1)[-1] == "xray":
            open(f"{sys.argv[2]}/xray", "wb").write(z.read(name))
PY
            fi
            chmod +x "$STATE_DIR/xray"
            rm -f "$STATE_DIR/xray.zip"
            echo "$STATE_DIR/xray" > "$STATE_DIR/xray.path"
            log "xray نصب شد: $("$STATE_DIR/xray" version | head -n1)"
            return 0
        fi
    done
    die "دانلود xray-core شکست خورد (اتصال به GitHub را چک کن)"
}

gen_credentials() {
    # Fresh UUID + REALITY keypair + short-id + SS2022 password.
    # These belong to THIS server only — nobody else has them.
    local bin="$1"
    UUID="$("$bin" uuid | tr -d '\r\n')"
    local keys
    keys="$("$bin" x25519)"
    # xray >= 24.10 نام‌ها را عوض کرده: PublicKey → Password (همان کلید عمومی
    # برای REALITY/pbk). هر دو شکل را می‌پذیریم تا روی هر نسخه‌ای درست کار کند.
    REALITY_PRIVATE="$(printf '%s\n' "$keys" | grep -iE '^(private ?key)' | head -n1 | awk '{print $2}' | tr -d '\r')"
    REALITY_PUBLIC="$(printf '%s\n' "$keys" | grep -iE '^(public ?key|password)' | head -n1 | awk '{print $2}' | tr -d '\r')"
    SHORT_ID="$(openssl rand -hex 8)"
    SS_PASSWORD="$(openssl rand -base64 32 | tr -d '\n')"
    [[ -n "$UUID" && -n "$REALITY_PRIVATE" && -n "$REALITY_PUBLIC" ]] \
        || die "ساخت کلیدها شکست خورد — خروجی xray x25519 را چک کن"
    export UUID REALITY_PRIVATE REALITY_PUBLIC SHORT_ID SS_PASSWORD DEST
    mkdir -p "$STATE_DIR"
    umask 077
    {
        printf 'UUID=%s\nREALITY_PRIVATE=%s\nREALITY_PUBLIC=%s\nSHORT_ID=%s\nSS_PASSWORD=%s\nDEST=%s\n' \
            "$UUID" "$REALITY_PRIVATE" "$REALITY_PUBLIC" "$SHORT_ID" "$SS_PASSWORD" "$DEST"
    } > "$CRED_FILE"
    chmod 600 "$CRED_FILE" || true
    log "کلیدهای تازه ساخته شد (فقط روی همین سرور): $CRED_FILE"
}

load_credentials() {
    [[ -f "$CRED_FILE" ]] || die "کلیدی نیست — اول: sudo bash setup.sh"
    # shellcheck disable=SC1090
    set -a; . "$CRED_FILE"; set +a
    export UUID REALITY_PRIVATE REALITY_PUBLIC SHORT_ID SS_PASSWORD DEST
}

server_ip() {
    if [[ -n "${SERVER_IP:-}" ]]; then
        echo "$SERVER_IP"
        return 0
    fi
    local ip=""
    ip="$(curl -4fsS --max-time 10 https://ifconfig.me 2>/dev/null || true)"
    if [[ -z "$ip" ]]; then
        ip="$(hostname -I 2>/dev/null | awk '{print $1}')"
    fi
    [[ -n "$ip" ]] || die "آی‌پی عمومی سرور پیدا نشد — SERVER_IP را دستی بده"
    echo "$ip"
}

write_config() {
    mkdir -p "$STATE_DIR"
    REALITY_PORT="$REALITY_PORT" SS_PORT="$SS_PORT" \
    CONFIG_FILE="$CONFIG_FILE" python3 - <<'PY'
import json, os
cfg = {
    "log": {"loglevel": "warning"},
    "inbounds": [
        {
            "listen": "0.0.0.0",
            "port": int(os.environ["REALITY_PORT"]),
            "protocol": "vless",
            "settings": {
                "clients": [{"id": os.environ["UUID"],
                             "flow": "xtls-rprx-vision"}],
                "decryption": "none",
            },
            "streamSettings": {
                "network": "tcp",
                "security": "reality",
                "realitySettings": {
                    "show": False,
                    "dest": f"{os.environ['DEST']}:443",
                    "xver": 0,
                    "serverNames": [os.environ["DEST"]],
                    "privateKey": os.environ["REALITY_PRIVATE"],
                    "shortIds": [os.environ["SHORT_ID"]],
                },
            },
        },
        {
            "listen": "0.0.0.0",
            "port": int(os.environ["SS_PORT"]),
            "protocol": "shadowsocks",
            "settings": {
                "method": "2022-blake3-aes-256-gcm",
                "password": os.environ["SS_PASSWORD"],
                "network": "tcp,udp",
            },
        },
    ],
    "outbounds": [{"protocol": "freedom", "tag": "direct"}],
}
open(os.environ["CONFIG_FILE"], "w", encoding="utf-8").write(
    json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
PY
    chmod 600 "$CONFIG_FILE" || true
    log "کانفیگ سرور نوشته شد: $CONFIG_FILE"
}

write_sub() {
    mkdir -p "$SUB_DIR"
    local ip="$1"
    REALITY_PORT="$REALITY_PORT" SS_PORT="$SS_PORT" SERVER_IP="$ip" \
    SUB_FILE="$SUB_FILE" python3 - <<'PY'
import base64, os
from urllib.parse import quote
ip = os.environ["SERVER_IP"]
vless = (
    f"vless://{os.environ['UUID']}@{ip}:{os.environ['REALITY_PORT']}"
    f"?encryption=none&flow=xtls-rprx-vision&security=reality"
    f"&sni={os.environ['DEST']}&fp=chrome"
    f"&pbk={os.environ['REALITY_PUBLIC']}&sid={os.environ['SHORT_ID']}"
    f"&type=tcp#{quote('MY-REALITY', safe='')}"
)
userinfo = base64.urlsafe_b64encode(
    f"2022-blake3-aes-256-gcm:{os.environ['SS_PASSWORD']}".encode()
).decode().rstrip("=")
ss = f"ss://{userinfo}@{ip}:{os.environ['SS_PORT']}#{quote('MY-SS2022', safe='')}"
open(os.environ["SUB_FILE"], "w", encoding="utf-8").write(vless + "\n" + ss + "\n")
PY
    chmod 644 "$SUB_FILE" || true
    log "ساب نوشته شد: $SUB_FILE"
}

enable_bbr() {
    # BBR روی مسیرهای پرافت‌وخیز ایران تفاوت محسوسی در سرعت و پایداری می‌دهد.
    if [[ "$DRY_RUN" == "1" ]]; then
        log "DRY_RUN: BBR فعال نشد"
        return 0
    fi
    local conf=/etc/sysctl.d/99-personal-xray.conf
    mkdir -p /etc/sysctl.d
    {
        printf 'net.core.default_qdisc=fq\n'
        printf 'net.ipv4.tcp_congestion_control=bbr\n'
        printf 'net.ipv4.tcp_fastopen=3\n'
        printf 'net.core.rmem_max=16777216\n'
        printf 'net.core.wmem_max=16777216\n'
    } > "$conf"
    sysctl --system >/dev/null 2>&1 || true
    local cc
    cc="$(sysctl -n net.ipv4.tcp_congestion_control 2>/dev/null || echo '?')"
    log "کنترل ازدحام: $cc (هدف: bbr)"
}

pick_dest() {
    # Reality باید خودش را جای سایتی جا بزند که (۱) از این سرور در دسترس است و
    # (۲) TLS 1.3 + HTTP/2 دارد؛ وگرنه دست‌دادن TLS لو می‌رود.
    local cands=() c
    if [[ "$DEST" != "auto" ]]; then
        cands=("$DEST")
    fi
    # ترتیب مهم است: www.microsoft.com در عمل دست‌دادن REALITY را رد می‌کند
    # (probe_reality.py: isHandshakeComplete=false) و dl.google.com هم SNI‌اش
    # در ایران بلاک است؛ bing/samsung هم سالم‌اند و هم در ایران بازند.
    cands+=("www.bing.com" "www.samsung.com" "www.apple.com" "www.microsoft.com" "dl.google.com")
    for c in "${cands[@]}"; do
        if python3 - "$c" <<'PYDEST' 2>/dev/null
import socket, ssl, sys
host = sys.argv[1]
ctx = ssl.create_default_context()
ctx.minimum_version = ssl.TLSVersion.TLSv1_3
ctx.set_alpn_protocols(["h2"])
with socket.create_connection((host, 443), timeout=6) as raw:
    with ctx.wrap_socket(raw, server_hostname=host) as tls:
        sys.exit(0 if tls.selected_alpn_protocol() == "h2" else 1)
PYDEST
        then
            echo "$c"
            return 0
        fi
    done
    echo "www.microsoft.com"
}

open_firewall() {
    if [[ "$DRY_RUN" == "1" ]]; then
        return 0
    fi
    if command -v ufw >/dev/null 2>&1; then
        ufw allow "$REALITY_PORT/tcp" >/dev/null 2>&1 || true
        ufw allow "$SS_PORT/tcp" >/dev/null 2>&1 || true
        ufw allow "$SS_PORT/udp" >/dev/null 2>&1 || true
        ufw allow "$SUB_PORT/tcp" >/dev/null 2>&1 || true
        log "ufw: پورت‌های $REALITY_PORT $SS_PORT $SUB_PORT باز شدند"
        return 0
    fi
    if command -v iptables >/dev/null 2>&1; then
        local item port proto
        for item in "$REALITY_PORT:tcp" "$SS_PORT:tcp" "$SS_PORT:udp" "$SUB_PORT:tcp"; do
            port="${item%%:*}"
            proto="${item##*:}"
            iptables -C INPUT -p "$proto" --dport "$port" -j ACCEPT 2>/dev/null \
                || iptables -I INPUT 1 -p "$proto" --dport "$port" -j ACCEPT 2>/dev/null || true
        done
        command -v netfilter-persistent >/dev/null 2>&1 && netfilter-persistent save >/dev/null 2>&1 || true
        log "iptables: پورت‌های $REALITY_PORT $SS_PORT $SUB_PORT باز شدند"
    fi
}

install_services() {
    if [[ "$DRY_RUN" == "1" ]]; then
        log "DRY_RUN: سرویس ساخته نمی‌شود (STATE_DIR=$STATE_DIR SUB_DIR=$SUB_DIR)"
        return 0
    fi
    local bin
    bin="$(cat "$STATE_DIR/xray.path" 2>/dev/null || xray_bin)"
    if command -v systemctl >/dev/null 2>&1; then
        cat > /etc/systemd/system/personal-xray.service <<EOF
[Unit]
Description=Personal Xray (dedicated)
After=network.target
[Service]
ExecStart=$bin run -c $CONFIG_FILE
Restart=on-failure
RestartSec=3
LimitNOFILE=65535
NoNewPrivileges=true
[Install]
WantedBy=multi-user.target
EOF
        cat > /etc/systemd/system/personal-sub.service <<EOF
[Unit]
Description=Personal subscription HTTP server
After=network.target
[Service]
WorkingDirectory=$SUB_DIR
ExecStart=/usr/bin/python3 -m http.server $SUB_PORT --bind 0.0.0.0 --directory $SUB_DIR
Restart=on-failure
RestartSec=3
[Install]
WantedBy=multi-user.target
EOF
        systemctl daemon-reload
        systemctl enable --now personal-xray personal-sub
        systemctl restart personal-xray personal-sub
    else
        log "systemd نیست — اجرای مستقیم در پس‌زمینه"
        pkill -f "personal-xray" 2>/dev/null || true
        nohup "$bin" run -c "$CONFIG_FILE" >"$STATE_DIR/xray.log" 2>&1 &
        nohup python3 -m http.server "$SUB_PORT" --bind 0.0.0.0 \
            --directory "$SUB_DIR" >"$STATE_DIR/sub.log" 2>&1 &
    fi
    open_firewall
}

print_links() {
    local ip="$1"
    echo
    echo "════════════════════════════════════════════════════"
    echo "  لینک اختصاصی شما (ثابت می‌ماند، کلیدها می‌چرخند):"
    echo "      http://$ip:$SUB_PORT/sub.txt"
    echo "  لینک‌ها:"
    cat "$SUB_FILE"
    echo "════════════════════════════════════════════════════"
    echo "  در اپ: Subscription ← این لینک. اگر وصل نشد:"
    echo "  ۱) فایروال ابری (پنل VPS) پورت‌های $REALITY_PORT/$SS_PORT/$SUB_PORT را باز کن"
    echo "     - در Oracle/Vultr/Hetzner از پنل Security List هم باید باز شود."
    echo "  ۲) تست از خط خودت (همان گیتِ ۶ سایت + تیک‌تاک/اینستا):"
    echo "     python3 verify_mine.py --sub http://$ip:$SUB_PORT/sub.txt"
    echo "  ۳) اگر می‌خواهی من هم از بیرون تست کنم، همین لینک را بفرست."
}

main() {
    local mode="${1:-install}"
    if [[ "$DRY_RUN" != "1" && "$(id -u)" != "0" && "$EUID" != "0" ]]; then
        die "با sudo اجرا کن: sudo bash setup.sh"
    fi
    case "$mode" in
        install|rotate)
            install_deps
            mkdir -p "$STATE_DIR" "$SUB_DIR"
            DEST="$(pick_dest)"
            log "Reality پشت: $DEST"
            enable_bbr
            install_xray
            local bin ip
            bin="$(xray_bin)"
            [[ -n "$bin" ]] || die "xray پیدا نشد"
            gen_credentials "$bin"
            ip="$(server_ip)"
            echo "$ip" > "$STATE_DIR/server_ip.txt"
            write_config
            write_sub "$ip"
            install_services
            print_links "$ip"
            ;;
        uninstall)
            if command -v systemctl >/dev/null 2>&1; then
                systemctl disable --now personal-xray personal-sub >/dev/null 2>&1 || true
                rm -f /etc/systemd/system/personal-xray.service \
                      /etc/systemd/system/personal-sub.service
                systemctl daemon-reload || true
            else
                pkill -f "personal-xray" >/dev/null 2>&1 || true
                pkill -f "http.server" >/dev/null 2>&1 || true
            fi
            if [[ "${PURGE:-0}" == "1" ]]; then
                rm -rf "$STATE_DIR" "$SUB_DIR"
                log "کلیدها و ساب پاک شدند"
            else
                log "سرویس‌ها حذف شدند؛ کلیدها ماندند در $STATE_DIR (PURGE=1 برای حذف کامل)"
            fi
            exit 0
            ;;
        show)
            load_credentials
            local ip
            ip="$(cat "$STATE_DIR/server_ip.txt" 2>/dev/null || server_ip)"
            [[ -f "$SUB_FILE" ]] || write_sub "$ip"
            print_links "$ip"
            ;;
        *)
            echo "Usage: sudo bash setup.sh [install|rotate|show]" >&2
            exit 2
            ;;
    esac
}

if [[ "${BASH_SOURCE[0]:-}" == "${0:-}" ]]; then
    main "$@"
fi
