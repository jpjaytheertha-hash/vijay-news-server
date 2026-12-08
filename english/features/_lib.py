"""Helpers for the VNN Special source files (english/features/src_*.py → english/features/<slot>_<name>.json).

Vijay, 2 Dec 2026: 30-minute one-theme explainers on central government / Army / RBI decisions – how the decision was
made, what citizens get, the benefits, the strategy – kept as back-up programming, one every ~2 hours on the stream.

Each source file calls feature(...) with chapters made by ch(...). A chapter is a list of sentences; every sentence
carries its own shot (rule 2: one shot per line):
    ("Spoken sentence.", "q:three to six word stock search|need1,need2")   – stock, whole-line search (rule 2, 30 Nov)
    ("Spoken sentence.", OFFICIAL_KEY)                                     – official photo/video from MEDIA
    ("Spoken sentence.", (OFFICIAL_KEY, start_seconds))                   – official video from that moment
The renderer (make_bulletin.py) turns each chapter into one "story" card + full-screen pictures + one caption line.
Numbers are written as words (the bulletin voice reads them as written). Never a news outlet's name (rule 4).
"""
import re

import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))


def ch(tag, place, headline, spoken, stat, stat_label, facts, sources, sentences):
    # Specials v2 lines can hold two short sentences ("Not a missile. A small drone."); QC wants one shot per
    # sentence, so each sentence gets its own shot (same picture spec, the renderer picks the next clip/photo).
    sentences = [(x, sp) for s_, sp in sentences for x in re.split(r"(?<=[.!?])\s+", s_.strip()) if x]
    return dict(tag=tag, place=place, headline=headline, spoken=spoken, stat=stat, stat_label=stat_label,
                facts=facts, sources=sources, sentences=sentences)


def film(place, headline, spoken, key, start, dur, fallback, sources, tag="OFFICIAL FILM", facts=None, speaker=None):
    """An official video played full screen with its own sound (make_bulletin.py "film"). fallback = one sentence read
    by the bulletin voice only if the film cannot be downloaded at render time."""
    return dict(tag=tag, place=place, headline=headline, spoken=spoken, stat="FILM", stat_label="official video",
                facts=facts or ["Official video", "Shown with its original sound", "Source credited on screen"],
                sources=sources, sentences=[(fallback, (key, start))], film=(key, start, dur), speaker=speaker)


def _shot(sentence, spec, media):
    words = sentence.split()
    line = " ".join(words[:5])
    if isinstance(spec, dict) and "fx" in spec:   # animated VNN data graphic (english/special_fx.py), 6 Dec 2026
        return {"line": line, "fx": spec["fx"], "credit": "VNN Graphics"}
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


def feature(slot, name, title, section, intro, chapters, media, out=None, youtube=None):
    stories = []
    for c in chapters:
        assert len(c["sentences"]) <= 14, ("max 14 shots per act (VN_MAX_SHOTS)", c["headline"])
        body = " ".join(s for s, _ in c["sentences"])
        shots = [_shot(s, sp, media) for s, sp in c["sentences"]]
        for sh in shots:   # the renderer finds each shot's start by its line text – it must be unique and present
            assert sh["line"] in body, sh["line"]
            assert body.count(sh["line"][:25]) == 1, ("line start not unique (renderer matches 25 chars)", sh["line"])
        st_extra = {}
        if c.get("film"):
            k_, s_, d_ = c["film"]; m_ = media[k_]
            st_extra["film"] = {"image": m_["image"], "credit": m_["credit"], "start": s_, "dur": d_}
            shots = [dict(shots[0], start=s_, dur=d_)]
            if c.get("speaker"): st_extra["speaker"] = c["speaker"]   # name strap on the person speaking (special look)
        stories.append({**st_extra,
            "tag": c["tag"], "section": section, "place": c["place"], "headline": c["headline"],
            "headline_spoken": c["spoken"], "stat": c["stat"], "stat_label": c["stat_label"], "facts": c["facts"],
            "body": body, "sources_checked": c["sources"].replace(" ; ", ", "), "shots": shots,
        })
    d = {"feature": {"slot": slot, "name": name, "title": title, "series": "VNN Special", "active": True,
                     "made": "2 Dec 2026", "facts_as_of": "2 Dec 2026"},
         "channel": "VNN English", "channel_en": "VNN", "byline": "A Vijay Melpal Production", "date_en": "",
         "intro": intro,
         # YouTube packaging (Vijay, 2 Dec 20:09, CHANNEL_RULES 4f): search-first title, short thumbnail hook (not the
         # title), keyword-rich first lines, tags, playlist. Chapters come from the render (featureN_chapters.txt).
         "youtube": youtube or {},
         "outro": "That was a VNN Special. Thank you for watching. You're watching VNN, Vijay News Network.",
         "stories": stories}
    # Vijay, 8 Dec 2026: QC rule 2g – every stock shot is LOOKED at and its visual_check written; the notes live in
    # visual_checks.json (slot_name -> {story number: text}) so rebuilding a Special from its src file keeps them.
    try:
        _vc = json.load(open(os.path.join(HERE, "visual_checks.json"))).get(f"{slot}_{name}", {})
        for _i, _s in enumerate(d["stories"], 1):
            if str(_i) in _vc: _s["visual_check"] = _vc[str(_i)]
    except FileNotFoundError: pass
    p = out or os.path.join(HERE, f"{slot}_{name}.json")
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
    words = sum(len(s["body"].split()) for s in stories) + sum(len(s["headline_spoken"].split()) for s in stories)
    print(f"{os.path.basename(p)}: {len(stories)} chapters, {words} spoken words, "
          f"{sum(len(s['shots']) for s in stories)} shots, "
          f"{sum(1 for s in stories for sh in s['shots'] if 'image' in sh)} official")
    return d
