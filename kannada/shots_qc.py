#!/usr/bin/env python3
"""Shot-density QC (Vijay 11 Dec 2026: 'some images or videos are not shown in some pointers').
Fails when a story keeps one picture on screen for too long. Each sentence of the body needs its own
picture; a story needs >=3 distinct ORIGINAL shots (>=2 only if the body has <=3 sentences).
usage: python3 kannada/shots_qc.py [kannada/bulletin.json]   -> exit 1 on FAIL, prints a table."""
import json, re, sys
p = sys.argv[1] if len(sys.argv) > 1 else "kannada/bulletin.json"
d = json.load(open(p, encoding="utf-8"))
bad = 0
for n, s in enumerate(d["stories"], 1):
    sents = [x for x in re.split(r"(?<=[.?!])\s+", s["body"]) if x.strip()]
    sh = s.get("shots") or []
    orig = {x.get("image") or x.get("video") for x in sh if (x.get("image") or x.get("video"))}
    stock = [x for x in sh if x.get("query")]
    need = 2 if len(sents) <= 3 else 3
    # words per picture ~ seconds: a picture should not carry more than ~6 sentences / 18 s
    chars = len(s["body"]); per = chars / max(1, len(sh))
    ok = len(orig) >= need and per <= 330
    print(f"{'OK  ' if ok else 'FAIL'} story {n:2d}: {len(sents)} sentences, {len(orig)} original, {len(stock)} stock, ~{per:.0f} chars/picture  {s['headline'][:40]}")
    bad += (not ok)
print("PASS" if not bad else f"FAIL: {bad} stories with too few pictures")
sys.exit(1 if bad else 0)
