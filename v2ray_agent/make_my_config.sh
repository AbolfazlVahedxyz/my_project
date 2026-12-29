#!/usr/bin/env bash
# کانفیگ اختصاصی‌ساز — روی خط خودتان داخل ایران اجرا کنید.
# VPN دیگری را خاموش کنید تا تست از خط واقعی شما انجام شود.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 personal_agent.py --local --serve "$@"
