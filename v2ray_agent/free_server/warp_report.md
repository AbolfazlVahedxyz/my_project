# سرور رایگان WARP

* ساخته‌شده: 2026-12-30T10:16Z
* endpoint: 
* endpoint‌های سالم: 

فایل‌های importable: warp.conf (Hiddify/WireGuard)، warp_xray.json (xray).

## لاگ‌ها
```
کلید ساخت: ERsOeZJw+NW8…  ثبت رایگان روی Cloudflare …
ذخیره شد: /home/runner/work/my_project/my_project/v2ray_agent/free_server/warp_key.json
  IPv4: 172.16.0.2  peer: bmXOC+F1FxEM…
120 endpoint کاندید، 20 کارگر …
هیچ endpoint‌ای جواب نداد: یا WARP روی این خط بلاک/throttle است، یا خروج UDP بسته است.
Traceback (most recent call last):
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 389, in <module>
    raise SystemExit(main())
                     ^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 384, in main
    return {"gen": cmd_gen, "scan": cmd_scan, "verify": cmd_verify,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 268, in cmd_verify
    best = json.loads(BEST_FILE.read_text())
                      ^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/pathlib.py", line 1027, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/pathlib.py", line 1013, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp_best.json'
```
