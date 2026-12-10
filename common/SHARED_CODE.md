# Shared code audit (10 Dec 2026) - what is duplicated between english/ and kannada/

Nothing below has been moved. Moving a script changes the render workflows that run it, so each item needs Vijay's "go" and is done one at a time, English and Kannada projects together.

## Identical today (safe first merge: move to `common/`, leave a 1-line wrapper or update the workflow path)
- `music.py` (158 lines), `reelcut.py` (389 lines) - byte-identical.

## Nearly identical
- `music2.py` (12 diff lines).

## Same job, diverged (merge only after a shared interface is agreed)
| Job | English | Kannada | Note |
|---|---|---|---|
| Vertical posts (full-bleed 9:16) | `vertical.py` 575 lines | `vertical_story.py` 222 lines | English owns the v5 rule; Kannada should reuse it with its own brand bug |
| Stock picture match | `pixabay_vis.py` (373) | `pixabay_vis.py` (327) | language-neutral scoring; best candidate for one shared module |
| YouTube upload | root `yt_upload.py` (English has no copy of its own) | `kannada/yt_upload.py` | the two files differ; compare before merging |
| Promo, shorts, brand, tts, make_bulletin | each own | each own | language/brand-specific; keep separate |
| Voice cloning for Specials | `specials_voice.py`, `features/f5_voice.py` | `f5_voice.py` | same F5 engine, two copies |

## Research already done twice (reuse instead of redoing)
Specials built separately by both channels on the same topic:
- **Census 2027** - EN `features/4_census_2027.json`, KN `features/3_census.json`
- **GST** - EN `features/3_gst_two_point_zero.json`, KN `features/8_gst.json` (+ `explainers/gst2.json`)
- **NavIC** - EN `features/12_navic.json`, KN `features/6_navic.json`

Already seeded in `registry.json` (`python3 common/registry.py gaps special` lists the 9 topics one channel still has to translate). Rule: **before a new Special, run `registry.py find <topic>` and `claim`**; if the other channel has it, translate and re-voice it (its official film, shots, numbers and `sources_checked` carry over) - do not research again. Next daily-Special topics should also be split by channel so the same day never repeats a theme.

## Merge order (proposed, each needs "go")
1. `music.py`, `reelcut.py` -> `common/` (zero behaviour change).
2. Specials: one topic list in the ledger, each topic built once in English facts, rendered per language.
3. `pixabay_vis.py` shared scoring module with language-neutral rules.
4. Vertical template: Kannada adopts English `vertical.py` v5 with its own `brand` bug.
5. Publishing tasks: one story list drives both channels' uploads (see English project `00-INDEX.md` section 5.2) - all of it uses `registry.py` + `posted.csv`.
