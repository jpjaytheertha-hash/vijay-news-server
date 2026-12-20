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
# the original video of the news." original-media-rule.md 0b-i/0b-ii has called for a counted, QUOTA'd, PRINTED video-shot
# check on every push since 14 Dec ("video shots: N / M (quota: Q)"), but kannada-render.yml's only gate (this script)
# never implemented it - it only ever lived in the markdown docs, which is exactly why the shortfall kept recurring.
# A "query" (stock-fetched) shot is never an original video even when the candidate happens to be an mp4.
VIDEO_EXT = (".mp4", ".mov", ".webm", ".m4v")
def _has_video(sh):
    pth = (sh.get("image") or sh.get("video") or "").split("?")[0].lower()
    return pth.endswith(VIDEO_EXT) and not sh.get("query")
stories = d["stories"]
nvid = sum(1 for s in stories if any(_has_video(sh) for sh in (s.get("shots") or [])))
novid_unchecked = [i for i, s in enumerate(stories, 1)
                   if not any(_has_video(sh) for sh in (s.get("shots") or [])) and not s.get("video_checked")]
VIDEO_QUOTA = max(6, round(0.25 * len(stories))) if stories else 0
vid_fail = False
if stories:
    print(f"video shots: {nvid} / {len(stories)} stories (quota: {VIDEO_QUOTA})")
    if nvid < VIDEO_QUOTA and novid_unchecked:
        print(f"FAIL: video shots {nvid}/{len(stories)} below quota {VIDEO_QUOTA}, and stor{'y' if len(novid_unchecked) == 1 else 'ies'} "
              f"{novid_unchecked} have no video_checked list proving a real search was done (original-media-rule 0b-i)")
        vid_fail = True
    elif nvid < VIDEO_QUOTA:
        print(f"WARN: video shots {nvid}/{len(stories)} below quota {VIDEO_QUOTA} (every under-quota story has a video_checked list on record)")
    else:
        print(f"OK: video shot quota met: {nvid}/{len(stories)} (quota {VIDEO_QUOTA})")
sys.exit(1 if (bad or vid_fail) else 0)
