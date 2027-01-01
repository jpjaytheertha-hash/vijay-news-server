# VNN COMMON REPOSITORY (Kannada + English) – read this before any new work

One shared place so the two channels never repeat research, pictures, videos or posts.
Lives in this repo (`common/`). Both channels' chats and scheduled tasks use the same files.

## PRINCIPLE (Vijay, 10 Dec 2026 14:14) – read this first
**Everything common to both channels is done ONCE, by ONE agent, and kept in ONE place. It splits ONLY at the customisation layer: language and script (Kannada vs English), plus the per-channel items in the table below.** No double research, no double downloads, no double analysis, no double fact-checking.

Test before any work: "Would the result differ because of language, script, voice, brand or account?" **No → common** (research desk / `common/`). **Yes → channel-specific**, built on top of the common material.

- Common (one copy): news selection and importance, facts and sources, numbers, dates, names and spellings in English, official pictures/videos/clips/maps (downloaded ONCE into `common/media/`, registered with `registry.py asset`; never re-download what `find` shows), Special topics and their structure/outline, Karnataka/India angle notes, posted log, trending/X reads, QC findings about a source picture (e.g. "face cut", "has text").
- Split at customisation only: script/translation (Kannada or English wording), voice and pronunciation, on-screen text and headline, number-card text, titles/thumbnails/descriptions/hashtags in the language, scroller/strip language, subtitles, account/handle, stream, daily caps.
- Rule of thumb: the Kannada and English channel tasks start from the SAME research file and the SAME media files; the only new work is writing the script in their own language and rendering with their own text, voice and layout.

## 3 steps, every time (costs no AI tokens)
1. **Find:** `python3 common/registry.py find <keyword>` – is the topic/picture/video already done?
2. **Claim:** `python3 common/registry.py claim <topic-id> <en|kn> <job>` – refused with "ALREADY …" if someone has it; then REUSE the listed file.
3. **Done:** `python3 common/registry.py done <topic-id> <en|kn> <job> <path-or-url>`; add every new picture/video with `asset`.

## What is shared and what is not
| Shared (do once, both use) | Per channel (never shared) |
|---|---|
| Research + verified facts + sources (`common/research/<topic-id>.md`, language-neutral, English notes) | Script, voice, thumbnail text, title, captions (Kannada vs English) |
| Pictures, official clips, maps, number cards without text (`common/media/`, index in registry `assets`) | Account, stream key, posting handles, voice key |
| Special/explainer topic list: the English Special is built first, Kannada translates it (standing rule 9 Dec) | Channel-specific rules (`english/CHANNEL_RULES.md`, `kannada/CHANNEL_RULES.md`) |
| Posted log `common/social/posted.csv` (date, channel, platform, topic-id, url) so the same story is not posted twice in a day on a platform | Daily caps per channel (posting-variety-rule) |
| Live-stream bulletin story pool: one topic list, each channel picks its own order | Live stream encoder/server |

## Inbox (only for things that are not a topic or an asset)
`registry.py inbox <en|kn>` at the start of every run (cheap: usually empty). Leave a note for the other channel: `registry.py msg <en|kn> <topic-id|-> "<text>" [--action]`. After handling: `registry.py ack <file>` (deletes it). Keep notes to 1-3 lines; facts/media go into research files and `asset`, not notes. Check what was already posted: `registry.py posted <topic-id>`; log yours: `registry.py post <en|kn> <platform> <id> <format> <url>`.

## Job names (use exactly)
`research` and `media` are ONE job for both channels (first to claim owns it; the other reuses). `special`, `reel`, `short`, `post`, `live` are per channel.

## Rules
- Text on pictures/cards: make the shared asset TEXT-FREE (or save the blank + the per-language version separately), so both can use it.
- Every asset records its source and licence (original/own, official PIB/MoD, Pixabay, etc.) – never an unlicensed photo.
- Facts older than 48 h: re-check before reuse; note `facts_as_of` in the research file.
- One topic id = `YYYY-MM-DD-short-english-slug`. Never create a second id for the same story: `find` first.
- Secrets are never written here.
- Conflicts: git pull before writing; One file per topic in `common/topics/` and one per note in `common/conversation/`, so two chats never conflict; every registry.py write already does pull --rebase, commit and push.

## INFOGRAPHICS (Vijay, 10 Dec 2026 18:38) – all channels, regular bulletins, Specials, science
For statistical news (share prices, indices, rates, percentages, counts, comparisons) the real video/picture keeps playing and an animated infographic panel comes over it on the right (like the data strip, never full screen): company logo (official file) or letter badge, big value, coloured up/down badge, a line that DRAWS itself rising or falling (type "line"), or bars, or a ring. Implemented once in `common/infographic.py`, used by english/ and kannada/ make_bulletin.py. Story field `infographics` (schema in the module's docstring): needs `source`; line needs >= 5 REAL points + `data_kind` (intraday|closing|indicative; indicative says so on screen); change sign must match the series. Logos: only an official logo file (company X profile image / press kit, fetched once via common/registry assets), else the ticker badge - never a drawn fake logo. Max 3 per story, not on the same sentence as a strip (the infographic wins). QC: `python3 common/infographic_qc.py <ch>/<file>.json` and LOOK at /tmp/ig_qc frames; science_gate fails invalid specs. Example: "Infosys and HCL shares rose" -> two line panels, one per sentence.

## BIGG BOSS PEOPLE GRAPHICS (Vijay, 10 Dec 2026 18:41) – Kannada BBK13 + Hindi BB20
Participants are shown as HUMAN ICONS with their small face photo inside the head (`common/bb_people.py`: `poll_card` = result bars carried by the icons, `grid_card` = top-5 / nominations / captain / who is in the house, `human_icon`, `face_circle`), never plain bars/boxes of names. Photos: official stills only (Colors / JioHotstar / contestant's own verified account), credited on the card; no AI faces; no photo -> initials badge. `p<1` gives growing bars for video frames. Pass fonts: {"title","body"} = script font (Kannada: Baloo Tamma 2 / Noto Sans Kannada; Hindi: a Devanagari font such as Noto Sans Devanagari/Mukta) + optional "latin_title"/"latin_body" for digits and Latin. Face detection uses OpenCV's Haar cascade when its xml is present, else an upper-centre crop: LOOK at every card (faces whole, nobody cut off, same icon size for all).


## COMMON vs OWN STORIES (Vijay, 14 Dec 2026 08:32) - the rule that stops double work
Every story is ONE of two kinds, decided when the lead enters `common/research/pool.md` (field `scope`, default common):
- **COMMON** (the same event matters to both audiences: India/world/national, sport, business, science, tech, breaking, most Specials): researched ONCE by the Research Desk (or by whichever channel meets it first when the pool lacks it): facts, 2 sources, numbers, official pictures/clips, `common/research/<topic-id>.md`, assets registered. The channels then ONLY do the language layer: write their own-language script, headline, spoken text, strips, voice, thumbnail.  NO second web search, NO second X read, NO second download for that story. A channel that needs one extra detail asks via `registry.py msg` or adds it to the shared file (never a private copy).
- **OWN** (unique to one channel): Kannada: Karnataka/state/Bengaluru/Kannada culture and Karnataka-only angles of a common story; English: items only the English audience/X needs. That channel researches it itself and registers it first: `registry.py topic <id> "<title>" kn` (or `en`). Registry then refuses the other channel's research claim ("UNIQUE to ...") so nobody repeats it. A Karnataka ANGLE on a common story is added to the common file as a "Karnataka angle" paragraph, not researched separately.
- If an OWN story later matters to both: `registry.py scope <id> common`.
Every story in english/bulletin.json, kannada/bulletin.json and the science/Special files carries `"topic_id": "<registry id>"` and `"scope": "common"|"own"`. Before pushing a bulletin run `python3 common/dup_check.py` (FAIL = missing topic_id, topic not in registry, common story without research file, own story that registry says is common/other channel's). It also prints COVERAGE: common topics one channel carries and the other lacks - add them (script only) instead of researching something new.
Order of work per edition: (1) `registry.py inbox`, (2) read pool.md, (3) pick stories: first common ones the OTHER channel already has, then own ones, (4) own research only for OWN stories or pool gaps, registered the moment it starts, (5) dup_check, (6) push.


## COMMON SPECIALS (Vijay, 14 Dec 2026 08:37) - one Special, two languages, no double work
**BOTH CHANNELS (Vijay, 24 Dec 2026 11:13): "both should have their language specific stories".** Every Special must be on BOTH channels, each in its own language. A Special is not finished until the other language version is built and published under that channel's rules. Clear waiting translations (`special_adapt.py gaps`) before any new topic, including topics already retired from air or dropped from features/ (recover the master from git history).
A VNN Special (English slots 1-14, Kannada ವಿಶೇಷ slots 1-8) is built ONCE as a MASTER: topic choice, research (`common/research/<id>.md`), the official pictures/clips/speakers (registered assets), the chapter plan, numbers/graphics and the shot order (one shot per sentence). The other channel then does ONLY the language layer with `common/special_adapt.py`:
1. `python3 common/special_adapt.py gaps` (and `registry.py gaps special`) at the start of every Special task: if the other channel has a finished master you do not have, THAT is today's Special (translate it) - do not pick a new topic until none is waiting. Only when nothing is waiting, build a new master (topic from the trend list / weekday theme) in your own language and register it.
2. `special_adapt.py export <master json>` -> `common/specials/<slot>_<name>.beats.json` (master sentences + shots + empty `tx` block). Fill `tx` for YOUR language: title, intro, outro, youtube packaging, credits map, per chapter headline/headline_spoken/tag/place/stat_label/facts, ONE sentence per master sentence (same order and count - the shot is bound to the sentence), translated graphic text (`fx`), strip titles. Re-tell it naturally (never word for word), numbers the channel's way (Kannada: words), your CHANNEL_RULES (voice, pronunciation, wording) apply.
3. `special_adapt.py check <beats>` until OK, then `import <beats> --slot N --name <name>` writes <channel>/features/N_name.json in the channel's own schema; push -> the normal features workflow renders, QC, voice. The shots, pictures, clips, speakers, strips and graphics come from the master unchanged: NO new research, NO new downloads, NO shot hunting.
4. Karnataka angle: the Kannada version may ADD a chapter (e.g. "what it means for Karnataka") researched by Kannada and registered as scope kn; add it in the Kannada JSON after import, not in the master. Facts that change (facts_as_of) are refreshed in the master's research file once; both channels re-export only the changed chapters.
5. A shot whose picture carries burned-in language text (`textimg`) or a film clip with its own captions is reused as is; credits keep the owner's name.
Status 14 Dec: tool tested EN->KN on slot 14 (round trip, schema, graphics text, strips); KN->EN path is built the same way but not yet used on a real Special; no render test yet. Backlog: English-only masters = brahmos_exports, census_2027, delimitation, gdp_growth, gst_two_point_zero, india_canada, labour_codes, navy_day, pay_commission, plastic_notes, rail_revolution, rbi_your_emi, shaurya_bhawan; Kannada-only masters = agnipath_extension, census, gst, iran_war, sagarmala (navic exists in both).

## SPECIAL-SPOTTING (Vijay, 1 Jan 2027 10:43 - STANDING)
Do not wait to be told. When 3+ official posts/videos (or a batch Vijay shares) cluster around ONE theme (tourism by state, state-wise schemes, festivals, defence exercises, sports wins, science missions), treat the cluster as a Special: claim topic in registry, collect ALL official video in HD once into common/media/<date>/ (registry asset), build the EN master, adapt KN (special_adapt.py), register `done` for both, and leave a `msg` for the other channel. Single shared video collection, two languages. Example: India Tourism (13 state clips) 1 Jan 2027, EN slot 10 + KN slot 6.
