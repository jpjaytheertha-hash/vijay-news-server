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
    if not SEARCHED.search(t): return False, "names no X/YouTube account or search - a website list does not prove no video exists"
    return True, ""
