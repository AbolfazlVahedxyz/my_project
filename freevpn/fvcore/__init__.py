"""FreeVPN core — dependency-free (stdlib only) tunnel kit for users in Iran.

Modules
-------
paths      : where data lives (~/.freevpn)
ui         : console output (Persian / English)
net        : mirror-aware HTTP downloader (raw.githubusercontent, jsDelivr, ...)
httpx      : tiny HTTP/S client with direct + proxy (CONNECT) support
sources    : registry of public, frequently-updated config sources
links      : thin shim over v2ray_agent/parser.py
collect    : fetch + parse + de-duplicate + rank
xraycore   : locate/download xray-core, build client configs
health     : live probe of one config (latency, exit IP/country)
runner     : long lived local proxy (SOCKS+HTTP) with automatic failover
export     : sub.txt / clash.yaml / sing-box / HTML / Telegram proxies
"""

__version__ = "1.0.0"
