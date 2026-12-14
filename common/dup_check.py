#!/usr/bin/env python3
"""NO-DOUBLE-WORK CHECK (Vijay, 14 Dec 2026). Run by both writers BEFORE pushing a bulletin, and by the desk each run.
    python3 common/dup_check.py [english/bulletin.json kannada/bulletin.json]      (defaults)
Every story must carry  "topic_id": "<registry id>"  and optionally  "scope": "common"|"own".
 common = the story exists (or will exist) in both channels: ONE research file common/research/<topic_id>.md, then each channel only writes its own-language script.
 own    = unique to this channel (Karnataka/state/Kannada culture for Kannada; US/world/business-only items for English): the channel researches it itself,
          registers it (registry.py topic <id> "<title>" en|kn) so the other channel does not repeat it.
Exit 1 on: story without topic_id; topic_id not in registry; a common story with no research file; a story marked own whose topic is scope=common/other channel;
the same topic_id in both bulletins but researched twice (research owner differs from the file) is reported as WARN.
Prints a coverage table: common topics the OTHER channel carries and this one lacks (candidates to add, no new research needed)."""
import json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
TOP = ROOT / "topics"; RES = ROOT / "research"
def load(p):
    d = json.load(open(p, encoding="utf-8")); return d.get("stories", [])
def topic(tid):
    f = TOP / (tid + ".json")
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
def main(argv):
    en_p = argv[0] if len(argv) > 0 else str(ROOT.parent / "english/bulletin.json")
    kn_p = argv[1] if len(argv) > 1 else str(ROOT.parent / "kannada/bulletin.json")
    chans = {"en": (en_p, load(en_p)), "kn": (kn_p, load(kn_p))}
    fails, warns, ids = [], [], {"en": {}, "kn": {}}
    for ch, (p, st) in chans.items():
        for i, s in enumerate(st, 1):
            tid = s.get("topic_id"); sc = s.get("scope", "common"); tag = "%s #%d" % (ch, i)
            if not tid: fails.append("%s: no topic_id (headline %r)" % (tag, str(s.get("headline", ""))[:50])); continue
            ids[ch][tid] = i; t = topic(tid)
            if t is None: fails.append("%s: topic_id %s not in registry (run: registry.py topic)" % (tag, tid)); continue
            tsc = t.get("scope", "common")
            if sc == "own":
                if tsc not in (ch,): fails.append("%s: marked own but registry scope=%s (register it: registry.py topic %s \"..\" %s)" % (tag, tsc, tid, ch))
            else:
                if not (RES / (tid + ".md")).exists() and not (t.get("jobs", {}).get("research:shared", {}).get("ref", "")):
                    fails.append("%s: common story %s has no research file/ref (write common/research/%s.md once)" % (tag, tid, tid))
                if tsc in ("en", "kn") and tsc != ch: fails.append("%s: %s is UNIQUE to %s - do not carry another channel's own story as common" % (tag, tid, tsc))
    both = set(ids["en"]) & set(ids["kn"])
    for tid in both:
        t = topic(tid) or {}
        j = t.get("jobs", {})
        if j.get("research:shared", {}).get("state") != "done": warns.append("%s in both bulletins but research not marked done" % tid)
    for a, b in (("en", "kn"), ("kn", "en")):
        miss = [tid for tid in ids[b] if tid not in ids[a] and (topic(tid) or {}).get("scope", "common") == "common"]
        if miss: print("COVERAGE: %s carries common topics %s lacks (no new research needed, just script): %s" % (b.upper(), a.upper(), ", ".join(miss)))
    print("stories en=%d kn=%d shared=%d" % (len(ids["en"]), len(ids["kn"]), len(both)))
    for w in warns: print("WARN", w)
    for f in fails: print("FAIL", f)
    print("RESULT", "FAIL" if fails else "PASS"); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
