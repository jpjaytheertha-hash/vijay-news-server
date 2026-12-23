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

# Vijay, 20 Dec 2026 13:54: "there are many news for which there is no original videos... ensure for each news you get
# the original video of the news." Vijay, 20 Dec 2026 16:14 (tightened, replaces the old quota): every story needs a
# real video. The ONLY exception is a story where an original video never existed at all for that news point -
# proven by a documented search ("video_checked" list here; English uses "no_official"), not just an empty/missing
# field. For a genuinely video-less story the fallback order is: (1) image, (2) AI-generated video/image. Any other
# story with no video and no documented proof none exists must be patched with a real video before this can pass -
# no quota, no aggregate average. A "query" (stock-fetched) shot is never an original video even when the candidate
# happens to be an mp4.
VIDEO_EXT = (".mp4", ".mov", ".webm", ".m4v")
def _has_video(sh):
    pth = (sh.get("image") or sh.get("video") or "").split("?")[0].lower()
    return pth.endswith(VIDEO_EXT) and not sh.get("query")
import os, sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from video_proof import proof_ok as _proof_ok
def _video_proof(s):
    # STRICT (Vijay, 21 Dec 2026 10:05): proof must name an X/YouTube account really checked and contain no access excuse
    return _proof_ok(s.get("video_checked"), s.get("no_official"))[0]
stories = d["stories"]
nvid = sum(1 for s in stories if any(_has_video(sh) for sh in (s.get("shots") or [])))
missing = [i for i, s in enumerate(stories, 1)
           if not any(_has_video(sh) for sh in (s.get("shots") or [])) and not _video_proof(s)]
vid_fail = False
if stories:
    print(f"video shots: {nvid} / {len(stories)} stories (zero-exceptions: every story needs video or documented proof none exists)")
    if missing:
        print(f"FAIL: stor{'y' if len(missing) == 1 else 'ies'} {missing} ha{'s' if len(missing) == 1 else 've'} no video and no "
              f"valid proof (video_checked must name the X/YouTube accounts checked, no access excuse) that no original "
              f"video exists - find and patch in a real video, or record a real X/YouTube search (Vijay, 21 Dec 2026 10:05)")
        for i in missing:
            print("   story", i, "->", _proof_ok(stories[i-1].get("video_checked"), stories[i-1].get("no_official"))[1])
        vid_fail = True
    else:
        print(f"OK: every story has either a real video ({nvid}/{len(stories)}) or documented proof none exists")
# SUBJECT-COVER (Vijay, 23 Dec 2026 11:55): every named person must be shown - common/subject_cover.py
import subject_cover as _sc
_sub = _sc.check(stories)
for _n, _k, _h in _sub:
    print(f"FAIL story {_n}: {_k} is named in the headline/first sentences but no shot shows them - add that person's own official photo/video (credit = their account) or declare it with shots[].shows = [\"{_k}\"] when they really are on screen  [{_h}]")
sys.exit(1 if (bad or vid_fail or _sub) else 0)
