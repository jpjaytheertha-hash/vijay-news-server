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


def FX(**k): return {"fx": dict({"seconds": 30}, **k)}   # 30 s: the finished graphic holds for a long line, never loops back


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
                        "sources_checked": c["sources"], "shots": shots})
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
