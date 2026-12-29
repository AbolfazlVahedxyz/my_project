#!/usr/bin/env bash
# Launcher for FreeVPN — no pip install, no virtualenv, stdlib only.
#
#   ./run.sh            → doctor  (what can this machine reach?)
#   ./run.sh up         → local proxy on 127.0.0.1:10808 (SOCKS) / :10809 (HTTP)
#   ./run.sh sub        → serve the subscription to your phone on the same Wi-Fi
set -euo pipefail
cd "$(dirname "$0")"

PY="${PYTHON:-python3}"
if ! command -v "$PY" >/dev/null 2>&1; then
    echo "python3 not found — install Python 3.9+ first" >&2
    exit 1
fi

if [ "$#" -eq 0 ]; then
    set -- doctor
fi
exec "$PY" freevpn.py "$@"
