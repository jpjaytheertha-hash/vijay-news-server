#!/usr/bin/env python3
"""VNN common story ledger - one JSON file per story, shared by VNN English (en) and VNN Kannada (kn).

Goal: research, official pictures and posting status are done ONCE. The second channel reads the
entry and only adds what is language-specific (script, voice, captions, its own uploads).
Stdlib only. One file per story => no git merge conflicts between the two channels.

  ledger.py find  <words...> [--days 3]          matching stories (token overlap), short summary
  ledger.py put   <key> --channel en|kn  [--research J] [--assets J] [--output J]   merge fields
  ledger.py status <key> --channel kn            what is done / still to do for that channel
  ledger.py todo  --channel kn [--days 2]        stories other channel did that this one has not posted
  ledger.py prune [--days 21]                    delete old entries
J = JSON text or @file.json.  Keys: lowercase-english-slug-YYYY-MM-DD (e.g. tata-transformation-prize-2026-11-30).
"""
import argparse, json, os, re, sys, time, datetime as dt

ROOT = os.environ.get("VN_LEDGER_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "ledger")
CHANNELS = ("en", "kn")
STEPS = ("bulletin", "youtube", "short", "fb", "ig", "x")  # per-channel output slots
STOP = set("the a an of in on at to for and is are was were with by from as new says say india indian".split())


def _path(key):
    if not re.fullmatch(r"[a-z0-9][a-z0-9\-]{2,90}", key):
        sys.exit(f"bad key '{key}': use lowercase-english-slug-YYYY-MM-DD")
    return os.path.join(ROOT, key + ".json")


def _load(key):
    p = _path(key)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {"key": key, "created": _now(), "research": {}, "assets": [], "outputs": {c: {} for c in CHANNELS}}


def _now():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d %H:%M IST")


def _j(s):
    if s is None:
        return None
    if s.startswith("@"):
        with open(s[1:], encoding="utf-8") as f:
            return json.load(f)
    return json.loads(s)


def _save(d):
    os.makedirs(ROOT, exist_ok=True)
    d["updated"] = _now()
    tmp = _path(d["key"]) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(tmp, _path(d["key"]))


def _tokens(s):
    return {t for t in re.findall(r"[a-z0-9]+", s.lower()) if t not in STOP and len(t) > 2}


def _entries(days):
    cutoff = time.time() - days * 86400
    if not os.path.isdir(ROOT):
        return
    for fn in sorted(os.listdir(ROOT)):
        if fn.endswith(".json"):
            p = os.path.join(ROOT, fn)
            if os.path.getmtime(p) >= cutoff:
                with open(p, encoding="utf-8") as f:
                    yield json.load(f)


def _done(d, ch):
    o = d["outputs"].get(ch, {})
    return [s for s in STEPS if o.get(s)]


def _merge_assets(old, new):
    seen = {a.get("url") or a.get("local"): a for a in old}
    for a in new:
        k = a.get("url") or a.get("local")
        if k:
            seen[k] = {**seen.get(k, {}), **a}
    return list(seen.values())


def cmd_find(a):
    q = _tokens(" ".join(a.words))
    hits = []
    for d in _entries(a.days):
        score = len(q & _tokens(d["key"].replace("-", " ") + " " + d.get("research", {}).get("headline", "")))
        if score >= max(1, min(2, len(q))):
            hits.append((score, d))
    for score, d in sorted(hits, key=lambda x: -x[0])[:5]:
        r = d.get("research", {})
        print(f"{d['key']}  match={score}  facts={len(r.get('facts', []))} sources={len(r.get('sources_checked', []))} "
              f"assets={len(d['assets'])}  en={','.join(_done(d, 'en')) or '-'}  kn={','.join(_done(d, 'kn')) or '-'}")
    if not hits:
        print("NO MATCH - research it, then `put` it so the other channel can reuse it")


def cmd_put(a):
    d = _load(a.key)
    if a.research:
        d["research"].update(_j(a.research))
    if a.assets:
        d["assets"] = _merge_assets(d["assets"], _j(a.assets))
    if a.output:
        d["outputs"].setdefault(a.channel, {}).update({k: v for k, v in _j(a.output).items() if k in STEPS})
    d.setdefault("first_researched_by", a.channel) if (a.research or a.assets) else None
    _save(d)
    print(f"saved {a.key}  en={','.join(_done(d, 'en')) or '-'}  kn={','.join(_done(d, 'kn')) or '-'}")


def cmd_status(a):
    d = _load(a.key)
    mine, other = a.channel, "kn" if a.channel == "en" else "en"
    r = d.get("research", {})
    print(f"{a.key}: researched_by={d.get('first_researched_by', '-')}  facts={len(r.get('facts', []))}  "
          f"sources_checked={len(r.get('sources_checked', []))}  official_assets={len(d['assets'])}")
    print(f"  {mine} done: {','.join(_done(d, mine)) or '-'} | to do: {','.join(s for s in STEPS if s not in _done(d, mine)) or '-'}")
    print(f"  {other} done: {','.join(_done(d, other)) or '-'}")


def cmd_todo(a):
    n = 0
    for d in _entries(a.days):
        other = "kn" if a.channel == "en" else "en"
        if _done(d, other) and not _done(d, a.channel):
            print(f"{d['key']}  ({other} has: {','.join(_done(d, other))}; research+assets ready: "
                  f"{len(d.get('research', {}).get('facts', []))} facts, {len(d['assets'])} assets)")
            n += 1
    print(f"{n} stories the other channel covered that {a.channel} has not")


def cmd_prune(a):
    cutoff, n = time.time() - a.days * 86400, 0
    for fn in os.listdir(ROOT) if os.path.isdir(ROOT) else []:
        p = os.path.join(ROOT, fn)
        if fn.endswith(".json") and os.path.getmtime(p) < cutoff:
            os.remove(p)
            n += 1
    print(f"pruned {n}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    f = s.add_parser("find"); f.add_argument("words", nargs="+"); f.add_argument("--days", type=int, default=3); f.set_defaults(fn=cmd_find)
    u = s.add_parser("put"); u.add_argument("key"); u.add_argument("--channel", choices=CHANNELS, required=True)
    for x in ("research", "assets", "output"):
        u.add_argument("--" + x)
    u.set_defaults(fn=cmd_put)
    t = s.add_parser("status"); t.add_argument("key"); t.add_argument("--channel", choices=CHANNELS, required=True); t.set_defaults(fn=cmd_status)
    o = s.add_parser("todo"); o.add_argument("--channel", choices=CHANNELS, required=True); o.add_argument("--days", type=int, default=2); o.set_defaults(fn=cmd_todo)
    r = s.add_parser("prune"); r.add_argument("--days", type=int, default=21); r.set_defaults(fn=cmd_prune)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
