"""Install FreeVPN as a background service (autostart + auto-restart).

Linux   : systemd --user unit (no root needed)
macOS   : launchd agent
Windows : Task Scheduler at logon via schtasks
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

from . import paths

SERVICE_NAME = "freevpn"


def _script() -> Path:
    return Path(__file__).resolve().parents[1] / "freevpn.py"


def _exe() -> str:
    return sys.executable or "python3"


def _quote(value: str) -> str:
    return f'"{value}"' if " " in value else value


def systemd_unit(extra_args: str = "") -> str:
    return f"""[Unit]
Description=FreeVPN local proxy (auto failover)
After=network-online.target

[Service]
Type=simple
ExecStart={_quote(_exe())} {_quote(str(_script()))} up {extra_args}
Restart=always
RestartSec=5
Environment=FREEVPN_HOME={paths.home()}
StandardOutput=append:{paths.log_file()}
StandardError=append:{paths.log_file()}

[Install]
WantedBy=default.target
"""


def launchd_plist(extra_args: str = "") -> str:
    args = [_exe(), str(_script()), "up"] + ([*extra_args.split()] if extra_args else [])
    args_xml = "".join(f"        <string>{a}</string>\n" for a in args)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
 "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.freevpn.proxy</string>
    <key>ProgramArguments</key>
    <array>
{args_xml}    </array>
    <key>RunAtLoad</key><true/>
    <key>KeepAlive</key><true/>
    <key>StandardOutPath</key><string>{paths.log_file()}</string>
    <key>StandardErrorPath</key><string>{paths.log_file()}</string>
</dict>
</plist>
"""


def install(extra_args: str = "", logger=print) -> bool:
    paths.ensure(paths.home())
    if paths.is_windows():
        command = (f'"{_exe()}" "{_script()}" up {extra_args}'.strip())
        result = subprocess.run(
            ["schtasks", "/Create", "/F", "/SC", "ONLOGON", "/TN", "FreeVPN",
             "/TR", command],
            capture_output=True, text=True)
        logger(result.stdout.strip() or result.stderr.strip())
        return result.returncode == 0

    if paths.is_macos():
        target = Path.home() / "Library" / "LaunchAgents" / "com.freevpn.proxy.plist"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(launchd_plist(extra_args), encoding="utf-8")
        subprocess.run(["launchctl", "unload", str(target)],
                       capture_output=True, text=True)
        result = subprocess.run(["launchctl", "load", str(target)],
                                capture_output=True, text=True)
        logger(result.stdout.strip() or result.stderr.strip())
        return result.returncode == 0

    unit_dir = Path.home() / ".config" / "systemd" / "user"
    unit_dir.mkdir(parents=True, exist_ok=True)
    unit = unit_dir / f"{SERVICE_NAME}.service"
    unit.write_text(systemd_unit(extra_args), encoding="utf-8")
    if not shutil.which("systemctl"):
        logger(f"  ! systemctl not found; unit written to {unit}")
        return False
    for cmd in (["systemctl", "--user", "daemon-reload"],
                ["systemctl", "--user", "enable", "--now", f"{SERVICE_NAME}.service"]):
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            logger(result.stderr.strip()[:300])
    logger(f"  ✓ systemd user unit installed: {unit}")
    logger("    وضعیت: systemctl --user status freevpn")
    logger("    لاگ:   journalctl --user -u freevpn -f")
    return True


def uninstall(logger=print) -> bool:
    if paths.is_windows():
        result = subprocess.run(["schtasks", "/Delete", "/F", "/TN", "FreeVPN"],
                                capture_output=True, text=True)
        logger(result.stdout.strip() or result.stderr.strip())
        return result.returncode == 0
    if paths.is_macos():
        target = Path.home() / "Library" / "LaunchAgents" / "com.freevpn.proxy.plist"
        subprocess.run(["launchctl", "unload", str(target)],
                       capture_output=True, text=True)
        try:
            target.unlink()
        except OSError:
            pass
        logger("  ✓ launchd agent removed")
        return True
    subprocess.run(["systemctl", "--user", "disable", "--now", f"{SERVICE_NAME}.service"],
                   capture_output=True, text=True)
    unit = Path.home() / ".config" / "systemd" / "user" / f"{SERVICE_NAME}.service"
    try:
        unit.unlink()
    except OSError:
        pass
    subprocess.run(["systemctl", "--user", "daemon-reload"], capture_output=True, text=True)
    logger("  ✓ systemd user unit removed")
    return True


def status() -> str:
    if paths.is_windows():
        result = subprocess.run(["schtasks", "/Query", "/TN", "FreeVPN"],
                                capture_output=True, text=True)
        return (result.stdout or result.stderr or "").strip()
    if paths.is_macos():
        return subprocess.run(["launchctl", "list"], capture_output=True,
                              text=True).stdout
    result = subprocess.run(["systemctl", "--user", "is-active", f"{SERVICE_NAME}.service"],
                            capture_output=True, text=True)
    return (result.stdout or result.stderr or "").strip()
