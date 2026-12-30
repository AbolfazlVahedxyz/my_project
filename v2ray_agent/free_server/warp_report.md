# سرور رایگان WARP

* ساخته‌شده: 2026-12-30T10:19Z
* endpoint: 
* endpoint‌های سالم: 

فایل‌های importable: warp.conf (Hiddify/WireGuard)، warp_xray.json (xray).

## لاگ‌ها
```
--- scan ---
    }
  ],
  "outbounds": [
    {
      "tag": "proxy",
      "protocol": "wireguard",
      "settings": {
        "secretKey": "4PiXyB4f5KEh/uB0uoeTAtbYbZy0/OcZ9PAvoaeEyFE=",
        "address": [
          "172.16.0.2/32",
          "2606:4700:110:8886:fea1:4d7d:35a5:1269/128"
        ],
        "peers": [
          {
            "publicKey": "bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=",
            "endpoint": "162.159.192.1:2408",
            "allowedIPs": [
              "0.0.0.0/0"
            ]
          }
        ],
        "mtu": 1280
      }
    },
    {
      "protocol": "freedom",
      "tag": "direct"
    }
  ]
}
--- verify ---
Traceback (most recent call last):
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 403, in <module>
    raise SystemExit(main())
                     ^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 398, in main
    return {"gen": cmd_gen, "scan": cmd_scan, "verify": cmd_verify,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/my_project/my_project/v2ray_agent/free_server/warp.py", line 282, in cmd_verify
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
