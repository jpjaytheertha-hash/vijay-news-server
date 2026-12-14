#!/usr/bin/env python3
"""COMMON SPECIALS (Vijay, 14 Dec 2026): one Special = ONE research + ONE media/shot plan, then a language layer per channel.
The finished Special of EITHER channel is the master: its chapters, facts, numbers, film clips, speakers, pictures and shot order are kept
as they are; only the words change. No new research, no new downloads, no new shot hunting for the second language.

  python3 common/special_adapt.py export <english|kannada>/features/<N>_<name>.json
        -> common/specials/<id>.beats.json  (master text per sentence + its shot + an EMPTY "tx" block for the target language)
  (the target-language writer fills "tx": one sentence per master sentence, same order, same count;  credits map; intro/outro/title/youtube)
  python3 common/special_adapt.py check  common/specials/<id>.beats.json         (what is still empty / mismatched)
  python3 common/special_adapt.py import common/specials/<id>.beats.json --slot N --name <name> [--out path]
        -> <target>/features/<N>_<name>.json (same schema as the master's channel: the renderer needs nothing new)
  python3 common/special_adapt.py gaps                                            (masters with no beats file / no translation yet)

Rules: one translated sentence per master sentence (the shot is bound to the sentence); a shot's "line" (first 5 words, unique in the chapter)
is recomputed from the translated sentence; picture credits are mapped through tx.credits (owner names stay, wording like 'official video' / 'File footage' is translated);
numbers in spoken text are written the target language's way (Kannada: words, no digits); never copy the source wording word for word - re-tell it naturally
(sentence for sentence, same facts, same order); the target channel's CHANNEL_RULES (voice, pronunciation, wording) still apply."""
import copy, glob, json, os, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent; REPO = ROOT.parent; OUT = ROOT / "specials"
LANG = {"english": "en", "kannada": "kn"}; DIR = {"en": "english", "kn": "kannada"}

def lang_of(path):
    return "kn" if "/kannada/" in os.path.abspath(path).replace("\\", "/") else "en"
def fx_leaves(x, path=()):
    """translatable strings inside a VNN graphic spec (title/kicker/label/rows/items/quote text ...): [(path, string)] in stable order"""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "type": continue
            out += fx_leaves(v, path + (k,))
    elif isinstance(x, list):
        for i, v in enumerate(x): out += fx_leaves(v, path + (i,))
    elif isinstance(x, str) and re.search(r"[^\W\d_]", x): out.append((path, x))
    return out
def fx_set(x, path, val):
    for p in path[:-1]: x = x[p]
    x[path[-1]] = val
def first5(t): return " ".join(t.split()[:5])
def split_body(body, shots):
    """body -> sentences aligned with shots (each shot's 'line' starts its sentence). Returns [(text, shot_without_line)]"""
    if len(shots) == 1: return [(body.strip(), {a: b for a, b in shots[0].items() if a != "line"})]   # film / single-shot chapter: whole body = one sentence
    pos = []; ok = []
    for sh in shots:
        i = body.find(sh["line"])
        if i < 0: print("WARN master shot not matched to any sentence (dropped, the renderer cannot place it either): %r" % sh["line"]); continue
        pos.append(i); ok.append(sh)
    shots = ok
    if pos != sorted(pos): raise SystemExit("shots not in body order")
    pos2 = pos + [len(body)]
    out = []
    for k, sh in enumerate(shots):
        txt = body[(0 if k == 0 else pos2[k]):pos2[k + 1]].strip()
        out.append((txt, {a: b for a, b in sh.items() if a != "line"}))
    return out
def export(path):
    d = json.load(open(path, encoding="utf-8")); src = lang_of(path); tgt = "kn" if src == "en" else "en"
    f = d["feature"]; name = f["name"]; slot = f["slot"]
    chapters, credits = [], {}
    for s in d["stories"]:
        sents = split_body(s["body"], s["shots"])
        strips = []
        for st in s.get("strips", []) or []:
            idx = next((i for i, (t, _) in enumerate(sents) if t.startswith(st["line"])), None)
            strips.append({"at": idx, "title": st.get("title", ""), "items": st.get("items", [])})
        for _, sh in sents:
            if sh.get("credit"): credits[sh["credit"]] = ""
        if s.get("film", {}).get("credit"): credits[s["film"]["credit"]] = ""
        fxs = {str(j): [v for _, v in fx_leaves(sh["fx"])] for j, (_, sh) in enumerate(sents) if "fx" in sh and fx_leaves(sh["fx"])}
        keep = {k: v for k, v in s.items() if k not in ("body", "shots", "strips", "headline", "headline_spoken", "tag", "place", "stat_label", "facts", "highlights")}
        chapters.append({"src": {"headline": s["headline"], "headline_spoken": s.get("headline_spoken", ""), "tag": s.get("tag", ""), "place": s.get("place", ""),
                                 "stat": s.get("stat", ""), "stat_label": s.get("stat_label", ""), "facts": s.get("facts", []), "sentences": [t for t, _ in sents], "strips": strips, "fx": fxs},
                         "shots": [sh for _, sh in sents], "keep": keep})
    tx = {"lang": tgt, "title": "", "intro": "", "outro": "", "youtube": {}, "credits": credits,
          "chapters": [{"headline": "", "headline_spoken": "", "tag": "", "place": "", "stat_label": "", "facts": [""] * len(c["src"]["facts"]),
                        "sentences": [""] * len(c["src"]["sentences"]), "fx": {j: [""] * len(v) for j, v in c["src"]["fx"].items()},
                        "strips": [{"at": st["at"], "title": "", "items": [["", i[1] if len(i) > 1 else ""] for i in st["items"]]} for st in c["src"]["strips"]]} for c in chapters]}
    base = {k: v for k, v in d.items() if k != "stories"}
    tid = "%s-%s" % (name, src)
    b = {"id": "%s_%s" % (slot, name), "source_lang": src, "source_file": os.path.relpath(path, REPO), "src_title": f.get("title") or f.get("title_kn"),
         "src_intro": d.get("intro", ""), "src_outro": d.get("outro", ""), "src_youtube": d.get("youtube") or f.get("youtube", {}), "template": base,
         "chapters": chapters, "tx": tx}
    OUT.mkdir(exist_ok=True); p = OUT / ("%s_%s.beats.json" % (slot, name))
    if p.exists():
        old = json.load(open(p, encoding="utf-8"))
        if old.get("tx", {}).get("title"): sys.exit("beats file already has a translation: %s (edit it, do not re-export)" % p)
    json.dump(b, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", p, "| chapters", len(chapters), "| sentences", sum(len(c["src"]["sentences"]) for c in chapters), "| credits to map", len(credits)); return p
def problems(b):
    tx = b["tx"]; P = []
    for k in ("title", "intro", "outro"):
        if not tx.get(k): P.append("tx.%s empty" % k)
    for k, v in tx["credits"].items():
        if not v: P.append("credit not mapped: %s" % k)
    for i, (c, t) in enumerate(zip(b["chapters"], tx["chapters"]), 1):
        n = len(c["src"]["sentences"])
        if len(t["sentences"]) != n: P.append("chapter %d: %d sentences, master has %d" % (i, len(t["sentences"]), n)); continue
        for k in ("headline", "headline_spoken", "stat_label"):
            if not t.get(k) and c["src"].get(k): P.append("chapter %d: %s empty" % (i, k))
        if any(not s.strip() for s in t["sentences"]): P.append("chapter %d: empty sentence" % i)
        if len(t["facts"]) != len(c["src"]["facts"]) or any(not x for x in t["facts"]): P.append("chapter %d: facts not translated" % i)
        firsts = [first5(s) for s in t["sentences"]]
        for j, fl in enumerate(firsts):
            if fl and sum(1 for o in firsts if o[:25] == fl[:25]) > 1: P.append("chapter %d sentence %d: first 25 characters not unique (renderer matches them)" % (i, j + 1))
        for j, v in c["src"]["fx"].items():
            tv = t.get("fx", {}).get(j)
            if tv is None or len(tv) != len(v) or any(not z.strip() for z in tv): P.append("chapter %d: graphic text of sentence %s (%d strings) not translated" % (i, int(j) + 1, len(v)))
        for st in t["strips"]:
            if not st["title"]: P.append("chapter %d: strip title empty" % i)
    return P
def do_import(path, slot, name, out=None):
    b = json.load(open(path, encoding="utf-8")); P = problems(b)
    if P: print("\n".join("PROBLEM " + p for p in P[:40])); sys.exit(1)
    tx = b["tx"]; tgt = tx["lang"]; d = copy.deepcopy(b["template"])
    stories = []
    for c, t in zip(b["chapters"], tx["chapters"]):
        keep = copy.deepcopy(c["keep"]); body = " ".join(t["sentences"]); shots = []
        for s, sh in zip(t["sentences"], c["shots"]):
            sh = copy.deepcopy(sh)
            if sh.get("credit"): sh["credit"] = tx["credits"].get(sh["credit"], sh["credit"])
            sh["line"] = first5(s); shots.append(sh)
        for j, tv in t.get("fx", {}).items():
            leaves = fx_leaves(shots[int(j)]["fx"])
            for (pth, _), z in zip(leaves, tv): fx_set(shots[int(j)]["fx"], pth, z)
        if keep.get("film") and keep["film"].get("credit"): keep["film"]["credit"] = tx["credits"].get(keep["film"]["credit"], keep["film"]["credit"])
        strips = [{"line": first5(t["sentences"][st["at"]]), "title": st["title"], "items": st["items"]} for st in t["strips"] if st["at"] is not None]
        o = dict(keep); o.update({"headline": t["headline"], "headline_spoken": t["headline_spoken"], "tag": t["tag"] or keep.get("tag", ""), "place": t["place"] or keep.get("place", ""),
                                  "stat_label": t["stat_label"], "facts": t["facts"], "highlights": t["facts"], "body": body, "shots": shots})
        if strips: o["strips"] = strips
        stories.append(o)
    d["stories"] = stories; d["intro"] = tx["intro"]; d["outro"] = tx["outro"]
    f = d["feature"]; f["slot"] = slot; f["name"] = name; f["active"] = True
    f["made"] = f["facts_as_of"] = (f.get("facts_as_of") or "")
    f["status"] = "built from the %s master %s via common/special_adapt.py (same research, same media, own language)" % (b["source_lang"].upper(), b["source_file"])
    if tgt == "kn":
        f["title_kn"] = tx["title"]; f.pop("title", None)
        d["channel"] = "ವಿಎನ್‌ಎನ್ ಕನ್ನಡ"; d["date_kn"] = d.pop("date_en", "ವಿಶೇಷ ವರದಿ"); f["series"] = "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ"
        if tx.get("youtube"): f["youtube"] = tx["youtube"]
        d.pop("youtube", None)
    else:
        f["title"] = tx["title"]; f.pop("title_kn", None); d["channel"] = "VNN English"
        if tx.get("youtube"): d["youtube"] = tx["youtube"]
        f.pop("youtube", None)
    p = out or str(REPO / DIR[tgt] / "features" / ("%s_%s.json" % (slot, name)))
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("wrote", p, "| chapters", len(stories)); return p
def gaps():
    have = {}
    for l in ("english", "kannada"):
        for p in glob.glob(str(REPO / l / "features" / "[0-9]*.json")):
            d = json.load(open(p, encoding="utf-8")); have.setdefault(d["feature"]["name"], {})[LANG[l]] = p
    for n, v in sorted(have.items()):
        b = glob.glob(str(OUT / ("*_%s.beats.json" % n)))
        print("%-22s %s%s%s" % (n, "EN " if "en" in v else "-- ", "KN " if "kn" in v else "-- ", (" beats:" + os.path.basename(b[0])) if b else ""))
def main(a):
    if not a: return print(__doc__)
    if a[0] == "export": export(a[1])
    elif a[0] == "check":
        b = json.load(open(a[1], encoding="utf-8")); P = problems(b); print("\n".join(P) if P else "OK"); sys.exit(1 if P else 0)
    elif a[0] == "import":
        sl = a[a.index("--slot") + 1]; nm = a[a.index("--name") + 1]; out = a[a.index("--out") + 1] if "--out" in a else None
        do_import(a[1], int(sl) if sl.isdigit() else sl, nm, out)
    elif a[0] == "gaps": gaps()
    else: print(__doc__)
main(sys.argv[1:])
