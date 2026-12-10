#!/usr/bin/env python3
"""Seed common/common/topics/ from existing english/features + kannada/features (no AI). Safe to re-run."""
import json, glob, re, os, subprocess, sys
R = os.path.join(os.path.dirname(__file__), "registry.py")
KEYS = [("army","army-agnipath"),("agnipath","army-agnipath"),("rbi","rbi-repo-emi"),("gst","gst-2"),("census","census-2027"),
 ("navic","navic"),("iran","iran-war-hormuz"),("sagarmala","sagarmala-2"),("labour","labour-codes"),("navy","navy-day"),
 ("rail","rail-revolution"),("gdp","gdp-growth"),("brahmos","brahmos-exports"),("delimitation","delimitation"),
 ("plastic","plastic-notes"),("pay_commission","pay-commission"),("canada","india-canada")]
def slug(name):
    for k, s in KEYS:
        if k in name: return s
    return re.sub(r"[^a-z0-9]+","-",name.lower()).strip("-")
def date(made):
    m = re.search(r"(\d{4})-(\d\d)-(\d\d)", made or "")
    if m: return "-".join(m.groups())
    m = re.search(r"(\d+) Dec", made or "")
    return "2026-12-%02d" % int(m.group(1)) if m else "2026-12-01"
def run(*a): subprocess.run([sys.executable, R, *a], check=True, stdout=subprocess.DEVNULL, env={**os.environ, "VNN_NOSYNC": "1"})
reg = json.load(open(os.path.join(os.path.dirname(__file__), "common/topics/")))["topics"]
for ch, folder in (("en","english"),("kn","kannada")):
    for f in sorted(glob.glob(f"{folder}/features/[0-9]*.json")):
        d = json.load(open(f, encoding="utf-8")); ft = d["feature"]
        s = slug(ft["name"]); title = ft.get("title") or ft.get("title_kn") or ft["name"]
        tid = next((k for k in reg if k.endswith("-"+s)), None) or date(ft.get("made")) + "-" + s
        if tid not in reg:
            run("topic", tid, title if ch == "en" else s); reg[tid] = {}
        elif ch == "en" and reg[tid].get("title") == s:
            pass
        try: run("claim", tid, ch, "special")
        except subprocess.CalledProcessError: pass
        run("done", tid, ch, "special", f)
        if not ft.get("active", True): print("inactive:", f)
print("seeded")
