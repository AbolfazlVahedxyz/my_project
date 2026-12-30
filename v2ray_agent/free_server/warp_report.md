# سرور رایگان WARP

* ساخته‌شده: 2026-12-30T10:14Z
* endpoint: 
* endpoint‌های سالم: 

فایل‌های importable: warp.conf (Hiddify/WireGuard)، warp_xray.json (xray).

## لاگ‌ها
```
کلید ساخت: jis/x6tHHzOH…  ثبت رایگان روی Cloudflare …
  ! v0a2158 tos=2026-12-30 -> HTTP 404 Not Found
  ! v0a2158 tos=2023-08-01 -> HTTP 404 Not Found
  ! v0a1922 tos=2026-12-30 -> HTTP 404 Not Found
  ! v0a1922 tos=2023-08-01 -> HTTP 404 Not Found
  ! v0i190228 tos=2026-12-30 -> HTTP 404 Not Found
  ! v0i190228 tos=2023-08-01 -> HTTP 404 Not Found
  ! v0a2090 tos=2026-12-30 -> HTTP 404 Not Found
  ! v0a2090 tos=2023-08-01 -> HTTP 404 Not Found
ثبت WARP شکست خورد: v0a2090 tos=2023-08-01 -> HTTP 404 Not Found
Traceback (most recent call last):
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 387, in <module>
    raise SystemExit(main())
                     ^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 382, in main
    return {"gen": cmd_gen, "scan": cmd_scan, "verify": cmd_verify,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 229, in cmd_scan
    key = json.loads(KEY_FILE.read_text())
                     ^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/pathlib.py", line 1027, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/pathlib.py", line 1013, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp_key.json'
Traceback (most recent call last):
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 387, in <module>
    raise SystemExit(main())
                     ^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 382, in main
    return {"gen": cmd_gen, "scan": cmd_scan, "verify": cmd_verify,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 265, in cmd_verify
    key = json.loads(KEY_FILE.read_text())
                     ^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/pathlib.py", line 1027, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/pathlib.py", line 1013, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp_key.json'
```
