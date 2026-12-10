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
