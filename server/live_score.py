"""Live cricket score card feed for the on-air overlay (Vijay, 19 Dec 2026 21:22: "once in 1 min for 5 sec
showing the scores, batters score, bowlers wickets"). Run repeatedly (every ~20s) by server/stream.sh's
score_update(); this script throttles its OWN network calls internally so the free API tier (100 hits/day,
cricketdata.org / CricAPI) is never exceeded - it only actually calls the API once every FETCH_EVERY seconds,
and no-ops instantly the rest of the time. Writes score1.txt/score2.txt/score3.txt (atomically) into the given
directory; drawtext's reload=1 picks these up every frame. No API key, no live match, or any fetch error ->
all three files go empty (an empty-text box is effectively invisible) and the stream is never affected.

Usage: python3 live_score.py <stream_dir>
Needs an API key in ~/.vnn_cricket_api_key (one line, from cricketdata.org / CricAPI "Lifetime Free" plan).
"""
import json, os, re, sys, time, urllib.request, urllib.error

KEY_FILE = os.path.expanduser("~/.vnn_cricket_api_key")
FETCH_EVERY = 300          # 5 min between real API calls while a match is live
IDLE_EVERY = 1800          # 30 min while no match is live (a match is picked up within 30 min of starting)
# Free tier = 100 hits/day PER KEY. Each channel's server has its own ~/.vnn_cricket_api_key; if two servers ever share
# one key the budget must be split, so each stops at DAILY_BUDGET (default 45 = half of 100) and the card simply keeps
# the last score until the next day (IST). Set VN_SCORE_DAILY=90 on a server that has its OWN key.
# A server that has its OWN key (not shared with the other channel) creates the marker file ~/.vnn_cricket_key_own
# (touch it) and then gets 90 calls/day; without the marker the safe shared-key budget of 45 applies.
DAILY_BUDGET = int(os.environ.get("VN_SCORE_DAILY") or (90 if os.path.exists(os.path.expanduser("~/.vnn_cricket_key_own")) else 45))
STATE_NAME = "live_score_state.json"


def api_key():
    try:
        return open(KEY_FILE).read().strip()
    except OSError:
        return ""


def get(url, timeout=20):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.loads(r.read())


def pick_match(matches):
    """Prefer a live (not finished) match; among several, prefer one involving India, else IPL, else the first."""
    live = [m for m in matches if m.get("matchStarted") and not m.get("matchEnded")]
    if not live:
        return None
    for m in live:
        teams = " ".join(m.get("teams") or []).lower()
        if "india" in teams:
            return m
    for m in live:
        if "ipl" in (m.get("name", "") + m.get("series_id", "") + m.get("matchType", "")).lower():
            return m
    return live[0]


def fmt_score(m):
    """Team score line, e.g. 'IND 187/4 (29.2 ov) vs SL'. CricAPI's 'score' list has one entry per completed/current
    innings: {"r":runs,"w":wkts,"o":overs,"inning":"<Team> Inning 1"}."""
    score = m.get("score") or []
    if not score:
        return (m.get("name") or "")[:60]
    cur = score[-1]
    team = re.sub(r"\s*Inning.*", "", cur.get("inning", "")).strip()
    abbr = "".join(w[0] for w in team.split()[:3]).upper() or team[:4].upper()
    teams = m.get("teams") or []
    other = next((t for t in teams if t.strip().lower() != team.strip().lower()), "")
    other_abbr = "".join(w[0] for w in other.split()[:3]).upper() if other else ""
    line = f"{abbr} {cur.get('r', '?')}/{cur.get('w', '?')} ({cur.get('o', '?')} ov)"
    if other_abbr:
        line += f" vs {other_abbr}"
    return line


def fmt_batters(m):
    """Current batters, if the plan's response includes them. Field names vary by API tier/version, so this
    tries several known shapes and otherwise leaves the line blank (team score line still shows) - revisit once
    there's a live key + live match to see the real field names (noted to Vijay as a day-1 known limitation)."""
    for key in ("batsman", "batsmen", "batting", "currentBatsmen"):
        bs = m.get(key)
        if isinstance(bs, list) and bs:
            parts = []
            for b in bs[:2]:
                name = b.get("name") or b.get("batsman") or ""
                runs = b.get("r") if b.get("r") is not None else b.get("runs")
                balls = b.get("b") if b.get("b") is not None else b.get("balls")
                if name and runs is not None:
                    parts.append(f"{name.split()[-1]} {runs}*" + (f" ({balls})" if balls is not None else ""))
            if parts:
                return " | ".join(parts)
    return ""


def fmt_bowler(m):
    for key in ("bowler", "bowlers", "bowling", "currentBowler"):
        bw = m.get(key)
        items = bw if isinstance(bw, list) else ([bw] if isinstance(bw, dict) else None)
        if items:
            b = items[0]
            name = b.get("name") or b.get("bowler") or ""
            w = b.get("w") if b.get("w") is not None else b.get("wickets")
            r = b.get("r") if b.get("r") is not None else b.get("runs")
            o = b.get("o") if b.get("o") is not None else b.get("overs")
            if name and w is not None:
                return f"{name.split()[-1]} {w}/{r} ({o} ov)"
    return ""


def write_atomic(path, text):
    tmp = path + ".tmp"
    open(tmp, "w").write(text)
    os.replace(tmp, path)


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    s1, s2, s3 = (os.path.join(d, f"score{i}.txt") for i in (1, 2, 3))
    state_path = os.path.join(d, STATE_NAME)
    try:
        state = json.load(open(state_path))
    except (OSError, ValueError):
        state = {}
    now = time.time()
    gap = FETCH_EVERY if state.get("live") else IDLE_EVERY
    if now - state.get("fetched_at", 0) < gap:
        return   # too soon - the on-screen card keeps showing whatever was last written
    day = time.strftime("%Y-%m-%d", time.gmtime(now + 19800))   # IST day
    if state.get("day") != day:
        state["day"], state["calls"] = day, 0
    if state.get("calls", 0) >= DAILY_BUDGET:
        state["fetched_at"] = now
        json.dump(state, open(state_path, "w")); return   # budget spent: keep last card until tomorrow
    state["fetched_at"] = now
    key = api_key()
    if not key:
        write_atomic(s1, ""); write_atomic(s2, ""); write_atomic(s3, "")
        json.dump(state, open(state_path, "w")); return
    try:
        state["calls"] = state.get("calls", 0) + 1
        r = get(f"https://api.cricapi.com/v1/currentMatches?apikey={key}&offset=0")
        matches = r.get("data") or []
        m = pick_match(matches)
        state["live"] = bool(m)
        if not m:
            write_atomic(s1, ""); write_atomic(s2, ""); write_atomic(s3, "")
        else:
            write_atomic(s1, fmt_score(m))
            write_atomic(s2, fmt_batters(m))
            write_atomic(s3, fmt_bowler(m))
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        pass   # leave whatever was last written; never raise into the caller
    json.dump(state, open(state_path, "w"))


if __name__ == "__main__":
    main()
