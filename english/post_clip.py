#!/usr/bin/env python3
"""post_clip.py – post ready-made vertical clips (english/social/clips/clips.json) to the VNN English Page + @vnnenglish
(Graph API, same checks and helpers as auto_social.py). State: english/social/cloud_posted.json. Dry run by default; --post posts."""
import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import auto_social as S

ap = argparse.ArgumentParser(); ap.add_argument("--post", action="store_true"); a = ap.parse_args()
tok = os.environ.get("FB_PAGE_TOKEN", "").strip()
if not tok: sys.exit("FB_PAGE_TOKEN missing")
acc = S.call("GET", f"{S.GRAPH}/me/accounts?fields=id,name,access_token,instagram_business_account&access_token={tok}").get("data", [])
pg = [x for x in acc if x.get("id") == "1366649706543039" and x.get("name") == "VNN English"]
if not pg or not pg[0].get("instagram_business_account"): sys.exit("VNN English Page / Instagram not reachable – stopping")
page = pg[0]["id"]; ig = pg[0]["instagram_business_account"]["id"]; tok = pg[0].get("access_token") or tok
if S.call("GET", f"{S.GRAPH}/{ig}?fields=username&access_token={tok}").get("username") != "vnnenglish": sys.exit("wrong Instagram")
done = json.load(open(S.STATE)) if os.path.exists(S.STATE) else {}
for c in json.load(open(os.path.join(HERE, "social", "clips", "clips.json"))):
    if c["key"] in done: print("already posted:", c["key"]); continue
    path = os.path.join(HERE, "social", "clips", c["file"]); print("clip", c["file"], os.path.getsize(path))
    if not a.post: continue
    cv = c.get("cover") or {}; cover_url = None                      # rule 4u: designed cover + safe-area check for every clip
    try:
        import cover as CV
        recent = [int(v["cover_hash"]) for v in list(done.values())[-30:] if isinstance(v, dict) and v.get("cover_hash")]
        cp = os.path.join(HERE, "social", "clips", "cover_" + os.path.splitext(c["file"])[0] + ".jpg")
        cr = CV.make_cover(path, cv.get("text", ""), cp, shape="9x16", t=float(cv.get("t", 2.0)), chip=cv.get("chip"), credit=cv.get("credit"), bug=not cv.get("no_bug"))
        bad = CV.validate(cr, cv.get("text", ""), recent, plain=not cv.get("text"))
        if bad: print("  COVER REJECTED: " + "; ".join(bad)); continue                  # strict: no valid cover, no post
        cover_url = S.publish_asset(cp, "cover_" + os.path.basename(cp)); cover_hash = cr["hash"]
    except Exception as e: print("  COVER FAILED:", e); continue
    url = S.publish_asset(path, "clip_" + c["file"]); r = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "headline": c["key"], "cover_hash": str(cover_hash)}
    for nm, fn, who in (("ig", S.post_ig, ig), ("fb", S.post_fb, page)):
        try: r[nm] = fn(who, tok, url, c["caption"], cover_url) if nm == "ig" else fn(who, tok, url, c["caption"]); print("  ", nm, "ok", r[nm])
        except Exception as e: print("  ", nm, "FAILED", str(e)[:300])
    if r.get("ig") or r.get("fb"):
        done[c["key"]] = r; json.dump(done, open(S.STATE, "w"), indent=1)
    time.sleep(60)
