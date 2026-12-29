# VNN RESEARCH DESK – one agent researches for both channels (plan, 10 Dec 2026)

## Why
Today each channel's task repeats the same expensive steps: X trending + official accounts in Chrome (~10 min), web research with 2 sources per fact, collecting official pictures/clips. Language-neutral work is done twice. The desk does it ONCE and both channels read it.

## What the desk does (language-neutral, English notes only)
1. Every run: read X trending + the official handles list (union of both channels' lists plus common/OFFICIAL_HANDLES.md, all categories) in ONE Chrome session; WebSearch the day's news.
2. Write/refresh `common/research/pool.md`: ≤30 leads, each = topic-id, one-line fact, section (state/India/world/sport/business/tech/science-edu/cinema), `facts_as_of`, ≥2 sources (private, never on air), importance 1-5, Karnataka angle y/n, official media (image/mp4 URL + owner), `kn_priority` / `en_priority`.
3. For leads with importance ≥4 or a Special candidate: full `common/research/<topic-id>.md` (template) + `registry.py topic/claim/done research` + `asset` for each official picture/clip (text-free, licence = official owner).
4. Special queue: English Special first; `registry.py gaps special` lists what Kannada still has to translate (9 topics on 10 Dec).
5. Never writes bulletin.json, scripts, voice, titles, thumbnails, never posts.

## What the channels do after
- English edition/hourly task: skip steps "X first" and "Research"; read pool.md, pick stories, write own bulletin + scripts. Fallback: if pool.md is older than 4 h or lacks the story, do own research and `registry.py` it (the other channel then reuses).
- Kannada edition/hourly/breaking/Vishesha: same; translate and localise (Karnataka angle), own voice and titles.
- Social tasks: read `common/social/posted.csv` + pool to pick the story, reuse media assets; append posted rows.
- Breaking: whichever channel's chat sees it first claims `research` for that topic id; the other reuses within the minute.

## Schedule (IST) – before the English runs at :21 (07:21…22:21); Kannada editions 06:01/17:01 use the previous run
06:45, 09:45, 12:45, 15:45, 18:45, 21:45 (6 runs/day). Cheaper variant: 4 runs (06:45, 11:45, 16:45, 21:45) + on-demand breaking.

## Token saving
- Scripts (no AI) for feeds/dedupe/registry; AI only to judge, verify and write facts.
- One X/Chrome session per run instead of 2+ (each channel's task has its own now).
- Pictures fetched and viewed once.
- pool.md is the only file the channels need to read (not the whole repo).

## Guards
- One owner: only the desk writes pool.md; channels write only their own files (git pull --rebase before pushing).
- Desk is read-only on X/Instagram (never post, like, follow, DM) as today.
- Facts older than 48 h re-checked before reuse.


## Update 14 Dec 2026: scope and failure fallback
- Every pool lead gets `scope: common` (default) or `own-kn` / `own-en`. The desk researches ONLY common leads and registers them (`topic <id> "<title>"`, `claim research`, `done`). Karnataka/state items and English-only items are listed as `own-kn` / `own-en` leads with the one-line fact and sources so the channel can pick them up, but the desk does not write their research files.
- The desk also lists "COVERAGE" in pool.md (common topics already scripted by one channel, not yet by the other) from `python3 common/dup_check.py`.
- If the desk run fails (usage limit, Chrome down) pool.md goes stale: the first channel edition that finds pool.md older than 4 h researches the missing COMMON stories ONCE, registers them, and messages the other channel (`registry.py msg`) - the other channel waits/reads it instead of researching in parallel.
