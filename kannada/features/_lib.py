"""Helpers for the Kannada ವಿಎನ್‌ಎನ್ ವಿಶೇಷ source files (kannada/features/src_*.py -> kannada/features/<slot>_<name>.json).
Same system as english/features/_lib.py. Each src file calls feature(...) with chapters made by ch(...).
A chapter is a list of (spoken chunk, shot spec); every chunk carries its own shot (rule 2: one shot per line):
    (text, "q:3-6 word search|need1,need2")    stock search
    (text, KEY) / (text, (KEY, start_sec))     official photo/video from MEDIA
    (text, "todo:what to download")            placeholder: official media still to be fetched (keeps active=False)
    (text, FX(type=..., ...))                  animated VNN data graphic (kannada/special_fx.py, 7 Dec 2026)
Numbers are written as Kannada words in the spoken text. Never a news outlet's name (rule 4).
feature(...) writes active=False while any shot is still a todo; the render workflow skips inactive slots.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))


def FX(**k): return {"fx": dict({"seconds": 30}, **k)}


# Vijay, 8 Dec 2026 07:02 (claude/data-strip-rule.md) + 8 Dec "Bottom blocks" for the Specials: NO full-screen number graphics.
# An FX(...) spec becomes a bottom data strip (story["strips"], drawn by make_bulletin.py over the playing picture) and the
# line keeps an ORIGINAL official picture (the chapter's nearest official shot). Labels/quotes/titles are not boxed.
def _fmt(v, dec=0):
    try: return f"{float(v):,.{dec}f}" if dec else f"{int(round(float(v))):,}"
    except (TypeError, ValueError): return str(v)


def fx_to_strip(fx):
    if fx.get("nostrip"): return None   # steps/labels are not numbers (rule 3)
    t = fx.get("type"); title = fx.get("kicker") or fx.get("title") or ""
    if t == "number":
        v = fx.get("show") or f"{fx.get('prefix', '')}{_fmt(fx['value'], int(fx.get('dec', 0)))}{fx.get('suffix', '')}".strip()
        items = [[v, fx.get("label", ""), "gold"]]
        if fx.get("from") not in (None, 0): items.insert(0, [_fmt(fx["from"]), "ಮೊದಲು", "white"])
        return {"title": title or fx.get("sub", ""), "items": items}
    if t == "versus":
        return {"title": title, "items": [[fx["left"][0], fx["left"][1], "white"], [fx["right"][0], fx["right"][1], "gold"]]}
    if t == "bars":
        return {"title": title, "items": [[_fmt(r[2]), r[0], "gold" if r[2] != r[1] else "white"] for r in fx["rows"][:5]]}
    if t == "ring":
        return {"title": title, "items": [[f"{_fmt(fx['value'])}{fx.get('suffix', '%')}", fx.get("label", ""), "gold"]]}
    if t == "timeline":
        act = int(fx.get("active", 0)) - 1
        return {"title": title, "items": [[w, x, "red" if i == act else "white"] for i, (w, x) in enumerate(fx["items"][:5])]}
    return None   # title / quote cards: not numbers -> no box (rule 3)


def _split(sentences):
    """One shot per SENTENCE (rule 2), like english/_lib.py; a very short sentence ("ಇದೂ ತಪ್ಪು.") stays with the previous one."""
    out = []
    for s_, sp in sentences:
        for x in re.split(r"(?<=[.!?])\s+", s_.strip()):
            if not x: continue
            if out and len(x) < 26: out[-1] = (out[-1][0] + " " + x, out[-1][1])
            else: out.append((x, sp))
    return out


def ch(tag, place, headline, spoken, stat, stat_label, facts, sources, sentences, icon="shield"):
    sentences = _split(sentences) if not any(isinstance(sp, str) and sp.startswith("todo:") for _, sp in sentences) else list(sentences)
    return dict(tag=tag, place=place, headline=headline, spoken=spoken, stat=stat, stat_label=stat_label,
                facts=facts, sources=sources, sentences=list(sentences), icon=icon)


def film(place, headline, spoken, key, start, dur, fallback, sources, tag="ಅಧಿಕೃತ ವಿಡಿಯೋ", facts=None, speaker=None):
    return dict(tag=tag, place=place, headline=headline, spoken=spoken, stat="FILM", stat_label="ಅಧಿಕೃತ ವಿಡಿಯೋ",
                facts=facts or ["ಅಧಿಕೃತ ವಿಡಿಯೋ", "ಮೂಲ ಧ್ವನಿಯೊಂದಿಗೆ"], sources=sources,
                sentences=[(fallback, (key, start))], film=(key, start, dur), speaker=speaker, icon="shield")


def _shot(text, spec, media):
    line = " ".join(text.split()[:5])
    if isinstance(spec, dict) and "fx" in spec:
        return {"line": line, "fx": spec["fx"], "credit": "ವಿಎನ್‌ಎನ್ ಗ್ರಾಫಿಕ್ಸ್", "textimg": True}
    if isinstance(spec, str) and spec.startswith("todo:"):
        return {"line": line, "official_todo": spec[5:].strip(), "credit": ""}
    if isinstance(spec, str) and spec.startswith("q:"):
        q, _, need = spec[2:].partition("|")
        return {"line": line, "query": q.strip(), "need": [n.strip() for n in need.split(",") if n.strip()]}
    key, start = ((spec + (None,))[:2] if isinstance(spec, tuple) else (spec, None))
    m = dict(media[key])
    sh = {"line": line, "image": m["image"], "credit": m["credit"]}
    for k in ("textimg", "dur", "slow"):
        if k in m: sh[k] = m[k]
    if start is not None: sh["start"] = start
    elif "start" in m: sh["start"] = m["start"]
    return sh


def feature(slot, name, title_kn, theme, chapters, media, youtube=None, made="", out=None, active=None, status="", intro=""):
    stories = []
    for c in chapters:
        assert len(c["sentences"]) <= 14, ("max 14 shots per act (VN_MAX_SHOTS)", c["headline"])
        body = " ".join(s for s, _ in c["sentences"])
        sents = c["sentences"]; strips = []
        offs = [i for i, (_, sp) in enumerate(sents) if not (isinstance(sp, dict) and "fx" in sp)]
        fixed = []
        for i, (s_, sp) in enumerate(sents):
            if isinstance(sp, dict) and "fx" in sp:
                st = fx_to_strip(sp["fx"])
                if st and len(strips) < 3: strips.append(dict(st, line=sp["fx"].get("at") or " ".join(s_.split()[:5])))
                j = min(offs, key=lambda k: (abs(k - i), k)) if offs else None
                sp = sents[j][1] if j is not None else sp
                if isinstance(sp, str) and not sp.startswith(("todo:", "q:")) and sp in media and media[sp]["image"].endswith(".mp4"):
                    sp = (sp, 12 + 9 * i)   # a later moment of the same official video
            fixed.append((s_, sp))
        c = dict(c, sentences=fixed)
        shots = [_shot(s, sp, media) for s, sp in c["sentences"]]
        for sh in shots:
            assert sh["line"] in body, sh["line"]
            assert body.count(sh["line"][:25]) == 1, ("line start not unique (renderer matches 25 chars)", sh["line"])
        n_off = sum(1 for sh in shots if "image" in sh)
        if n_off < 2 and not any("official_todo" in sh for sh in shots):
            raise AssertionError(("rule 0b: at least 2 ORIGINAL official shots per chapter", c["headline"], n_off))
        rs = lambda x: x.replace("₹", "ರೂ ") if isinstance(x, str) else [rs(y) for y in x]   # the ticker/card fonts have no ₹ glyph
        c = dict(c, headline=rs(c["headline"]), stat=rs(c["stat"]), stat_label=rs(c["stat_label"]), facts=rs(c["facts"]))
        extra = {}
        if c.get("film"):
            k_, s_, d_ = c["film"]; m_ = media[k_]
            extra["film"] = {"image": m_["image"], "credit": m_["credit"], "start": s_, "dur": d_}
            shots = [dict(shots[0], start=s_, dur=d_)]
            if c.get("speaker"): extra["speaker"] = c["speaker"]
        stories.append({**extra, "section": "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ", "tag": c["tag"], "place": c["place"], "icon": c["icon"],
                        "headline": c["headline"], "headline_spoken": c["spoken"], "stat": c["stat"],
                        "stat_label": c["stat_label"], "facts": c["facts"], "highlights": c["facts"], "body": body,
                        "sources_checked": c["sources"], "shots": shots, **({"strips": strips} if strips else {})})
    todo = sum(1 for s in stories for sh in s["shots"] if "official_todo" in sh)
    d = {"feature": {"slot": slot, "name": name, "title_kn": title_kn, "series": "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ", "theme": theme,
                     "made": made, "facts_as_of": made, "active": (todo == 0) if active is None else (active and todo == 0),
                     "status": status, "youtube": youtube or {}},
         "channel": "ವಿಎನ್‌ಎನ್ ಕನ್ನಡ", "channel_en": "VNN", "byline": "A Vijaymelpal Production", "date_kn": "",
         "intro": intro, "outro": "ಇದು ವಿಎನ್‌ಎನ್ ವಿಶೇಷ. ನೀವು ವೀಕ್ಷಿಸುತ್ತಿರುವುದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡ.",
         "stories": stories}
    p = out or os.path.join(HERE, f"{slot}_{name}.json")
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
    words = sum(len(s["body"].split()) + len(s["headline_spoken"].split()) for s in stories)
    print(f"{os.path.basename(p)}: {len(stories)} chapters, {words} words, {sum(len(s['shots']) for s in stories)} shots, "
          f"{todo} todo, active={d['feature']['active']}")
    return d
