#!/usr/bin/env python3
"""Transform build_clash.py output into a Clash provider pool file.

Usage: transform_pool.py <raw_yaml> <stderr_log> <country> <out_yaml>
- drops public-vpn (university relay) nodes
- orders clean (proxy=false) first by speed, then volunteers by speed
- renames to <CC>-干净N-<host> / <CC>-备选N-<host>
- adds dialer-proxy: "前置-机场" (group defined in the main Clash Mi config)
Exits non-zero and writes nothing if the pool would be empty.
"""
import json, re, sys, yaml

raw_yaml, log_path, cc, out_yaml = sys.argv[1:5]
proxies = yaml.safe_load(open(raw_yaml))["proxies"]
txt = open(log_path).read()
m = re.search(r"\[\{.*\}\]\s*$", txt, re.S)
meta = {n["name"]: n for n in json.loads(m.group(0))} if m else {}

def clean(p):
    return meta.get(p["name"], {}).get("ip_check", {}).get("proxy") is False

def public(p):
    return str(meta.get(p["name"], {}).get("host", "")).startswith("public-vpn")

def key(p):
    n = meta.get(p["name"], {})
    return (-(n.get("speed_mbps") or 0), n.get("sessions") or 999)

clean_nodes = sorted([p for p in proxies if clean(p) and not public(p)], key=key)
vol_nodes = sorted([p for p in proxies if not clean(p) and not public(p)], key=key)
out = []
for i, p in enumerate(clean_nodes, 1):
    q = dict(p); q["name"] = f"{cc}-干净{i}"; q["dialer-proxy"] = "前置-机场"; out.append(q)
for i, p in enumerate(vol_nodes, 1):
    q = dict(p); q["name"] = f"{cc}-备选{i}"; q["dialer-proxy"] = "前置-机场"; out.append(q)
if not out:
    print("empty pool, keeping previous file", file=sys.stderr); sys.exit(1)
with open(out_yaml, "w") as f:
    yaml.dump({"proxies": out}, f, allow_unicode=True, sort_keys=False, width=120)
print(f"{cc}: clean={len(clean_nodes)} vol={len(vol_nodes)} -> {out_yaml}")
