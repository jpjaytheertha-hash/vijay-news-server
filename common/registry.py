#!/usr/bin/env python3
"""VNN common registry (Kannada + English). No AI tokens. Run from anywhere in the repo.
One file per topic (common/topics/<id>.json) and one file per note (common/conversation/) => no git merge conflicts.
Every WRITE command does: git pull --rebase -> change -> commit -> push (retries). Set VNN_NOSYNC=1 to skip git (tests).

  find <words>                      does a topic/asset exist? (run FIRST)  - searches id, title, assets
  topic <id> "<title>" [common|en|kn]   create topic (id YYYY-MM-DD-english-slug); scope default common
  scope <id> <common|en|kn>         common = ONE research for both (default); en/kn = UNIQUE to that channel, only it researches it
  claim <id> <en|kn> <job>          "I am doing it"; refused with ALREADY ... if taken -> reuse the ref
  done  <id> <en|kn> <job> [ref]    finished; ref = file path or URL
  asset <id> <kind> <path|url> <source/licence> [note]   kind: image|video|audio|card|clip|map
  list [claimed|done]               all jobs
  gaps [job]                        done by one channel, not the other (default special)
  post <en|kn> <platform> <id> <format> <url>   append to social/posted.csv
  posted <id>                       where this topic was already posted
  msg <from en|kn> <topic-id|-> "<text>" [--action]   leave a note for the OTHER channel
  inbox <en|kn>                     unread notes addressed to you
  ack <note-file-name>              handled -> note deleted
Jobs: research, media (ONE shared job for both channels) ; special, reel, short, post, live (per channel).
"""
import json, os, sys, time, subprocess, pathlib, glob, re
ROOT = pathlib.Path(__file__).resolve().parent
TOP, CONV, SOC = ROOT / "topics", ROOT / "conversation", ROOT / "social" / "posted.csv"
SHARED = ("research", "media")
def now(): return time.strftime("%Y-%m-%d %H:%M IST", time.gmtime(time.time() + 19800))
def git(*a, check=False):
    return subprocess.run(["git", "-C", str(ROOT.parent), *a], capture_output=True, text=True, check=check)
def sync_in():
    if os.environ.get("VNN_NOSYNC"): return
    git("pull", "--rebase", "--autostash", "-q", "origin", "main")
def sync_out(msg):
    if os.environ.get("VNN_NOSYNC"): return
    git("add", "-A", "common")
    if git("diff", "--cached", "--quiet").returncode == 0: return
    git("commit", "-qm", "common: " + msg)
    for _ in range(4):
        if git("push", "-q", "origin", "HEAD:main").returncode == 0: return
        git("pull", "--rebase", "--autostash", "-q", "origin", "main")
    print("WARNING: push failed; change is local only")
def load_all():
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(TOP.glob("*.json"))}
def save(tid, t):
    TOP.mkdir(exist_ok=True); (TOP / (tid + ".json")).write_text(json.dumps(t, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
def need(a, n): 
    if len(a) < n: sys.exit(__doc__)
def main(a):
    if not a: return print(__doc__)
    c = a[0]; w = c in ("topic","scope","claim","done","asset","post","msg","ack")
    if w or c in ("find","list","gaps","posted","inbox"): sync_in()
    if c == "find":
        need(a, 2); q = [x.lower() for x in a[1:]]
        for k, t in load_all().items():
            blob = (k + " " + t.get("title", "") + " " + json.dumps(t.get("assets", []), ensure_ascii=False)).lower()
            if all(x in blob for x in q):
                print(k, "|", t.get("title"), "| scope=" + t.get("scope", "common"), "|", {j: v["state"] + "/" + v["by"] for j, v in t["jobs"].items()}, "|", len(t["assets"]), "assets",
                      "| research file" if (ROOT / "research" / (k + ".md")).exists() else "")
        return
    if c == "list":
        want = a[1] if len(a) > 1 else None
        for k, t in load_all().items():
            for j, v in t["jobs"].items():
                if not want or v["state"] == want: print(k, j, v["state"], v["by"], v["at"])
        return
    if c == "gaps":
        job = a[1] if len(a) > 1 else "special"
        for k, t in load_all().items():
            e, n = (t["jobs"].get(job + ":" + x, {}).get("state") for x in ("en", "kn"))
            if e == "done" and n != "done": print("kn missing:", k, "|", t["title"])
            if n == "done" and e != "done": print("en missing:", k, "|", t["title"])
        return
    if c == "topic":
        need(a, 3)
        if not (TOP / (a[1] + ".json")).exists():
            sc = a[3] if len(a) > 3 and a[3] in ("common", "en", "kn") else "common"
            save(a[1], {"title": a[2], "created": now(), "scope": sc, "jobs": {}, "assets": []}); sync_out("topic " + a[1])
        return print("ok")
    if c == "scope":
        need(a, 3); f = TOP / (a[1] + ".json")
        if not f.exists() or a[2] not in ("common", "en", "kn"): sys.exit("usage: scope <existing-id> <common|en|kn>")
        t = json.loads(f.read_text(encoding="utf-8")); t["scope"] = a[2]; save(a[1], t); sync_out("scope %s %s" % (a[1], a[2])); return print("ok", a[2])
    if c in ("claim", "done"):
        need(a, 4); tid, ch, job = a[1:4]; f = TOP / (tid + ".json")
        if not f.exists(): sys.exit("no such topic: create it with  topic <id> \"<title>\"  (find first!)")
        t = json.loads(f.read_text(encoding="utf-8"))
        sc = t.get("scope", "common")
        if c == "claim" and job in SHARED and sc in ("en", "kn") and sc != ch:
            sys.exit("UNIQUE to %s (scope=%s): this story is that channel's own - do not research it; if it should be common run: scope %s common" % (sc, sc, tid))
        key = job + ":" + ("shared" if job in SHARED else ch); cur = t["jobs"].get(key)
        if c == "claim" and cur and cur["state"] in ("claimed", "done") and cur["by"] != ch:
            sys.exit("ALREADY %s by %s at %s -> reuse: %s" % (cur["state"], cur["by"], cur["at"], cur.get("ref", "")))
        t["jobs"][key] = {"state": "claimed" if c == "claim" else "done", "by": ch, "at": now(), "ref": a[4] if len(a) > 4 else (cur or {}).get("ref", "")}
        save(tid, t); sync_out("%s %s %s %s" % (c, tid, ch, job)); return print("ok", key)
    if c == "asset":
        need(a, 5); f = TOP / (a[1] + ".json")
        if not f.exists(): sys.exit("no such topic")
        t = json.loads(f.read_text(encoding="utf-8"))
        if any(x["path"] == a[3] for x in t["assets"]): return print("already registered")
        t["assets"].append({"kind": a[2], "path": a[3], "source": a[4], "note": a[5] if len(a) > 5 else "", "added": now()})
        save(a[1], t); sync_out("asset " + a[1]); return print("ok")
    if c == "post":
        need(a, 6); SOC.parent.mkdir(exist_ok=True)
        with open(SOC, "a", encoding="utf-8") as f: f.write(",".join([time.strftime("%Y-%m-%d", time.gmtime(time.time()+19800)), a[1], a[2], a[3], a[4], a[5]]) + "\n")
        sync_out("post " + a[3]); return print("ok")
    if c == "posted":
        need(a, 2)
        for l in SOC.read_text(encoding="utf-8").splitlines():
            if a[1] in l: print(l)
        return
    if c == "msg":
        need(a, 4); frm, tid, text = a[1], a[2], a[3]; to = "kn" if frm == "en" else "en"; CONV.mkdir(exist_ok=True)
        n = len(list(CONV.glob("*.md"))) + 1
        name = "%s-%s-%03d.md" % (time.strftime("%Y%m%d-%H%M", time.gmtime(time.time()+19800)), frm, n)
        (CONV / name).write_text("from: %s\nto: %s\ntopic: %s\naction: %s\nat: %s\n\n%s\n" % (frm, to, tid, "yes" if "--action" in a else "no", now(), text), encoding="utf-8")
        sync_out("msg " + name); return print("sent", name)
    if c == "inbox":
        need(a, 2)
        for p in sorted(CONV.glob("*.md")):
            s = p.read_text(encoding="utf-8")
            if re.search(r"^to: %s$" % a[1], s, re.M): print("== " + p.name + "\n" + s)
        return
    if c == "ack":
        need(a, 2); p = CONV / a[1]
        if p.exists(): p.unlink(); sync_out("ack " + a[1])
        return print("ok")
    print(__doc__)
main(sys.argv[1:])
