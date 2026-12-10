#!/usr/bin/env python3
"""VNN common registry: one place both channels check BEFORE doing any work.
No AI tokens needed. Data lives in common/registry.json.

  registry.py find <words>                 -> does a topic/asset already exist? (run this first)
  registry.py claim <id> <channel> <job>   -> say "I am doing this" (en|kn|both; job: research|media|special|reel|short|post|live)
  registry.py done  <id> <channel> <job> [path-or-url]
  registry.py topic <id> "<title>"         -> create topic (id like 2026-12-10-rbi-repo)
  registry.py asset <id> <kind> <path> <source/licence> [note]   -> kind: image|video|audio|card|clip
  registry.py list [open|claimed|done]
  registry.py gaps [job]                   -> done in one channel but not the other (default job: special)
"""
import json, sys, time, pathlib
F = pathlib.Path(__file__).with_name("registry.json")
def load():
    return json.loads(F.read_text()) if F.exists() else {"topics": {}}
def save(d):
    F.write_text(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True))
def now(): return time.strftime("%Y-%m-%d %H:%M IST", time.gmtime(time.time()+19800))
def main(a):
    if not a or (len(a) < 2 and a[0] not in ("list", "gaps")): print(__doc__); return
    d = load()
    T = d["topics"]
    if a[0] == "find":
        q = [w.lower() for w in a[1:]]
        for k, t in T.items():
            blob = (k + " " + t.get("title", "") + " " + json.dumps(t.get("assets", []), ensure_ascii=False)).lower()
            if all(w in blob for w in q):
                print(k, "|", t.get("title"), "|", {j: v.get("state") + "/" + v.get("by", "") for j, v in t.get("jobs", {}).items()}, "|", len(t.get("assets", [])), "assets")
        return
    if a[0] == "gaps":  # gaps <job>: done by one channel, not yet by the other
        job = a[1] if len(a) > 1 else "special"
        for k, t in sorted(T.items()):
            j = t["jobs"]; e, n = j.get(job + ":en", {}).get("state"), j.get(job + ":kn", {}).get("state")
            if e == "done" and n != "done": print("kn missing:", k, "|", t["title"])
            if n == "done" and e != "done": print("en missing:", k, "|", t["title"])
        return
    if a[0] == "topic":
        T.setdefault(a[1], {"title": a[2], "created": now(), "jobs": {}, "assets": []}); save(d); print("ok"); return
    if a[0] == "list":
        want = a[1] if len(a) > 1 else None
        for k, t in T.items():
            for j, v in t["jobs"].items():
                if not want or v["state"] == want: print(k, j, v["state"], v.get("by"), v.get("at"))
        return
    t = T.get(a[1])
    if t is None: sys.exit("no such topic; create with: topic <id> \"<title>\"")
    if a[0] in ("claim", "done"):
        ch, job = a[2], a[3]
        key = job + ":" + ("shared" if job in ("research", "media") else ch)  # research/media are language-neutral: ONE owner for both
        cur = t["jobs"].get(key)
        if a[0] == "claim" and cur and cur["state"] in ("claimed", "done"):
            sys.exit("ALREADY %s by %s at %s -> reuse: %s" % (cur["state"], cur["by"], cur["at"], cur.get("ref", "")))
        t["jobs"][key] = {"state": "claimed" if a[0] == "claim" else "done", "by": ch, "at": now(), "ref": a[4] if len(a) > 4 else (cur or {}).get("ref", "")}
        save(d); print("ok", key); return
    if a[0] == "asset":
        t["assets"].append({"kind": a[2], "path": a[3], "source": a[4], "note": a[5] if len(a) > 5 else "", "added": now()}); save(d); print("ok"); return
main(sys.argv[1:])
