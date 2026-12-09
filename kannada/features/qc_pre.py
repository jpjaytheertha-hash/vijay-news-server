"""Pre-render STRICT QC for a Special JSON (Vijay, 8 Dec 2026: "why don't you have all best practices as a strict rule for all elements?").
Run: python3 kannada/features/qc_pre.py kannada/features/N_name.json   (exit 1 = do NOT render/publish)
Checks, per rule 0b / 2f / picture-relevance-rule: every shot is an ORIGINAL official picture/video that EXISTS, has a credit,
no stock queries, no duplicated credit prefix, no picture reused more than MAXREP times, no outlet names, intro/outro present,
chapter count/words sane, every chapter has >=2 distinct pictures."""
import json, os, sys, collections, re
f = sys.argv[1]; d = json.load(open(f)); K = os.path.dirname(os.path.dirname(os.path.abspath(f)))
MAXREP = 6; bad = []
def exists(p):
    return p.startswith("https://") or os.path.exists(os.path.join(K, p)) or os.path.exists(os.path.join(K, "features", p))
use = collections.Counter(); words = 0
OUTLETS = ("ಅಲ್ ಜಜೀರಾ", "Al Jazeera", "Reuters", "BBC", "CNN", "NDTV", "Times of India", "The Hindu")
for i, s in enumerate(d["stories"], 1):
    words += len(s["body"].split())
    pics = set()
    for sh in s["shots"]:
        im, cr = sh.get("image"), sh.get("credit", "")
        if sh.get("query"): bad.append(f"ch{i} stock query '{sh['query']}' (no stock in Specials)"); continue
        if not im: bad.append(f"ch{i} shot without picture: {sh.get('line')}"); continue
        if not exists(im): bad.append(f"ch{i} picture missing: {im}")
        if not cr: bad.append(f"ch{i} no credit: {im}")
        if cr.startswith("ಚಿತ್ರ ಕೃಪೆ: ಚಿತ್ರ") or cr.count("ಚಿತ್ರ ಕೃಪೆ:") > 1: bad.append(f"ch{i} duplicated credit prefix: {cr}")
        use[im] += 1; pics.add(im)
    if len(pics) < 2 and not s.get("film"): bad.append(f"ch{i} '{s['tag']}' has fewer than 2 distinct pictures")
    for o in OUTLETS:
        if o in s["body"] or o in s.get("headline", ""): bad.append(f"ch{i} names an outlet: {o}")
for im, n in use.items():
    if n > MAXREP: bad.append(f"picture reused {n}x (max {MAXREP}): {im}")
if not d.get("intro") or not d.get("outro"): bad.append("intro/outro missing")
if words < 2300: bad.append(f"only {words} words (<2300: likely under 20 min)")
print(f"{os.path.basename(f)}: {len(d['stories'])} chapters, {words} words, {sum(use.values())} shots, {len(use)} distinct pictures")
for b in bad: print("FAIL:", b)
print("PRE-QC", "FAIL" if bad else "PASS"); sys.exit(1 if bad else 0)
