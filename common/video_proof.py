"""Strict proof that NO original video exists for a story (Vijay, 21 Dec 2026 10:05: "Yes make it strict").
Why: on 21 Dec English aired 2/30 stories with a real video and Kannada 4/14; the rest passed the gate on a note such
as "Checked pib.gov.in ... no video found" or "X not reachable: no Chrome in this cloud run". A website list or an access
excuse is not proof that no video exists - videos live on X/YouTube. A note counts ONLY if it
  1. names at least one X/YouTube account or search that was really checked (an @handle, x.com, YouTube), AND
  2. contains no access excuse (not reachable, no Chrome, cloud run, blocked, forbidden, not downloadable, embed only ...).
Otherwise the story FAILS: patch in a real video (or an official clip) or run the check properly on the Mac (Chrome)."""
import re
EXCUSE = re.compile(r"(?i)not reachable|unreachable|no chrome|cloud run|no device|blocked|forbidden|refused|could not|couldn.t|"
                    r"cannot|can.t (open|reach|access)|unavailable|no access|not downloadable|no downloadable|"
                    r"not available for download|embed only|trailer embed|not fetched|were not|was not able")
SEARCHED = re.compile(r"(?i)@\w{2,}|x\.com/|twitter\.com/|youtube\.com/|youtu\.be/|\byoutube\b|\bX search\b|\(X\)")
# 22 Dec 2026 (Vijay: "again a lot of news bulletin missing original video"): writers dismissed real official clips as
# "no landscape video" / "portrait only" / "square clip". The renderers show portrait and square clips WHOLE over a blurred
# fill (english/make_bulletin.py ~l.186, kannada/make_bulletin.py ~l.210), so orientation is never a reason to say no video exists.
ORIENT = re.compile(r"(?i)landscape|portrait|\bsquare\b|vertical|9:16|4:5|1080x1920|1080x1080|720x1280")
def _flat(p):
    if not p: return ""
    if isinstance(p, (list, tuple)): return " ; ".join(str(x) for x in p)
    return str(p)
def proof_ok(*notes):
    """-> (ok, reason). notes = no_official / video_checked values of one story."""
    t = " ; ".join(_flat(n) for n in notes if n).strip()
    if not t: return False, "no proof written"
    m = EXCUSE.search(t)
    if m: return False, f"access excuse, not a check ('{m.group(0)}')"
    m = ORIENT.search(t)
    if m: return False, f"orientation is not a reason ('{m.group(0)}'): a portrait/square official clip is used whole over a blurred fill - use it"
    if not SEARCHED.search(t): return False, "names no X/YouTube account or search - a website list does not prove no video exists"
    return True, ""
