# VNN Kannada (formerly Vijay News Kannada) – edition task (morning 06:01 / evening 17:01 IST)

Since 29 Nov 2026 the Kannada channel (@VNNKannada, owner Vijay) is rendered by GitHub Actions; the live stream (since 29 Nov 17:08 from the Mac's GO_LIVE_CLOUD.command with the clock, later the Oracle A1 server) plays the release `kannada-live`. Never write to the Mac, never wait for the Mac's live.log. **A new render goes to release `kannada-qc` and reaches air only via the "Kannada promote to live" workflow after QC (step 6).** Work unattended; ask no questions.

## 0. Rulebook first
Read `kannada/CHANNEL_RULES.md` in this repository. Every rule there is STRICT and applies together with this file; where they differ, CHANNEL_RULES.md wins (story count, body length, shots per story, voice, layout, "never mention news sources", official pictures, number cards, viral story …).

## 1. Previous editions
Read `kannada/bulletin.json` (the edition on air) and the newest 1–2 files in `kannada/archive/`, so you do not repeat stories (a story may return only with a real new development), do not reuse the previous tech sub-topic, and do not cover the same film twice in a row.

## 2. X first (compulsory, ~10 min)
Load the Chrome tools in ONE ToolSearch call (tabs_context_mcp, tabs_create_mcp, navigate, get_page_text, computer, javascript_tool, tabs_close_mcp); tabs_context_mcp (createIfEmpty true); work in ONE new tab; close it when done. Vijay's Chrome is signed in to X (read only – never post, like, repost, follow, reply or open DMs; never sign in). Read posts since the previous edition from: x.com/blrcitytraffic, BlrCityPolice, DgpKarnataka, OfficialBMRCL, CMofKarnataka, siddaramaiah, DKShivakumar, PMOIndia, narendramodi, PIB_India, isro, RBI, GBAChiefComm, GBA_office, comm_blr_south, and x.com/explore/tabs/trending (real news topics only). Check each account is the official one. News = advisories with real public impact (closures, diversions, Metro changes, safety warnings, official major arrests), official announcements (decisions, schemes, launches), and the most-discussed real news topic (confirmed by a reliable outlet). At least 2 stories from X when such posts exist. If Chrome does not answer after one retry, use WebSearch and say so in the notification.
**Instagram too (Vijay, 2 Dec 07:57):** open instagram.com/<handle> for narendramodi, gba_office, bscc.gba, blrcitypolice, bengalurutrafficpolice, cpsouthblr, dcptrafficeast, acp.whitefield.trf, halairporttraffic (read only; verified badge + matching name; skip if Instagram asks to sign in and say so). Posts since the previous edition are story LEADS (CHANNEL_RULES 2g).
**Official pictures/video** of those posts (and of every person, team, film, company, event named – CHANNEL_RULES 2): collect `pbs.twimg.com/media` image URLs (name=large) and `video.twimg.com` mp4 URLs with javascript_tool; use them as shots with the account as credit. Only official accounts; never news outlets, journalists, fans or private persons; no victims, minors, graphic content; accused persons' faces blurred (CHANNEL_RULES 2).

## 3. Research
WebSearch/WebFetch the day's news; confirm every fact in ≥2 reliable sources; write every line freshly in plain spoken Kannada (never copy wording). Story mix, count (about 26), length (75–110 words, 5–6 sentences) and order: CHANNEL_RULES.md section 4. Neutral politics; no unverified claims; no speculation about private persons.

## 4. Write `kannada/bulletin.json`
Structure (UTF-8 JSON):
```
{ "channel": "ವಿಎನ್‌ಎನ್ ಕನ್ನಡ", "channel_en": "VNN", "byline": "A Vijaymelpal Production",
  "date_kn": "<Kannada month> <day>, <year> | <Kannada weekday>",
  "intro": "<greeting>, ವಿಎನ್‌ಎನ್ ಕನ್ನಡಕ್ಕೆ ಸ್ವಾಗತ. ರಾಜ್ಯ, ದೇಶ, ವಿದೇಶ, ಕ್ರೀಡೆ, ಸಿನಿಮಾ, ವಾಣಿಜ್ಯ ಮತ್ತು ತಂತ್ರಜ್ಞಾನ ಲೋಕದ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು ಇಲ್ಲಿವೆ.",
  "outro": "ಇವು ಈಗಿನ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು. ಇತ್ತೀಚಿನ ಸುದ್ದಿಗಳೊಂದಿಗೆ ಶೀಘ್ರದಲ್ಲೇ ಮತ್ತೆ ಬರುತ್ತೇವೆ. ನೀವು ವೀಕ್ಷಿಸುತ್ತಿರುವುದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡ. ನಮಸ್ಕಾರ.",
  "stories": [ { "section", "tag", "place", "headline" (≤45 chars, on screen), "headline_spoken" (one complete spoken sentence, numbers as words),
                "data_story" (true ONLY when numbers or analysis are the point of the story – votes, prices, scores, budgets, rates, polls, comparisons; otherwise false/omit – Vijay 7 Dec 20:56: the boxed number + highlight lines show ONLY for data stories, every other story shows just high-quality picture/video with headline and tag chip), "stat" (≤5 chars), "stat_label", "icon", "facts" [3] (the first 2 are the on-screen HIGHLIGHT lines – Vijay 30 Nov 19:58: short summaries, ≤ ~40 chars, key fact/number, no full stop; optional "highlights" [1-2] overrides them), "source" (our record only – never shown or spoken),
                "body" (spoken script, numbers/dates as words), "shots" [ {"line": "<first 3–5 words of the sentence, verbatim from body>",
                "query": "<English stock search>" | "image": "<https URL or pictures/<file>>", "credit": "<official owner> (ಎಕ್ಸ್)",
                "need": [...], "place": true, "textimg": true for posters/press notes } ],
                "image_query", "image_queries" [2], "place_query" } ] }
```
Greeting: morning edition "ಶುಭೋದಯ" (it is switched to "ನಮಸ್ಕಾರ" at 11:00 by a separate task); evening edition "ಶುಭ ಸಂಜೆ". No spoken date or weekday in the intro. **Use the intro sentence exactly as in the structure above – never add a time of day to it ("ಬೆಳಗಿನ ಸುದ್ದಿ", "ಸಂಜೆಯ ಸುದ್ದಿ", "ಇಂದು ಬೆಳಗ್ಗೆ" …)**: an edition stays on air for 11+ hours (Vijay, 29 Nov 17:13: at 5 PM the news said "ಬೆಳಗಿನ ಸುದ್ದಿ"). The same in the outro and in headlines/bodies: no "this morning/this evening" wording that goes stale – say ಇಂದು or the time of the event. Never "subscribe", never "ಮತ್ತೆ ಸಿಗೋಣ", never bulletin times. Prices: ಏರಿಕೆ/ಇಳಿಕೆ. On-screen text: ರೂ. not ₹.
**STRICT (8 Dec): NO full-screen boxed cards. Numbers/analysis go in `story["strips"]` (bottom blocks over the playing picture), only real numbers, max 3 per story – see CHANNEL_RULES.md.**
Shots: one per sentence, matching WHO/WHAT/WHERE (CHANNEL_RULES 2, 2a checklist). Official media first; then Pixabay stock queries; then AI pictures (Canva, at most a few, labelled automatically). A picture you download (official photo/video, AI export) goes into `kannada/pictures/<source>_<topic>.<ext>` in the repo and the shot uses `"image": "pictures/<file>"`.
**Original official pictures are compulsory – CHANNEL_RULES 0b: ≥2 per story, stock never for a named thing, ≤1 stock shot per story, no `no_official` stories:** before writing shots, for EVERY story list the people, bodies, events and products in it and search X (Latest, `from:<official handle> <keyword>`, `filter:images`/`filter:videos`) and the official websites for their own photos/videos. Every story needs ≥1 official shot (named person on the line that names them; fresh event video on the event lines), otherwise `"no_official": "<accounts checked>"`. Then the whole-bulletin pass: print a table story → sentences → shots and fix anything that only matches a word.
FRESHNESS + COVERAGE (CHANNEL_RULES 4n, Vijay 9 Dec 10:10, STRICT): before pushing, compare the headlines with the previous edition (newest `kannada/archive/` file) – at most 50% may be carried over (a continued story counts as new only with a real new development in its headline and first sentence); and the edition must contain at least 3 science / research / education stories (global, India, Karnataka; sections "ವಿಜ್ಞಾನ ಸುದ್ದಿ" / "ಶಿಕ್ಷಣ ಸುದ್ದಿ"). Put "fresh N / carried M / science-edu K" in the notification.
Validate with python3: count stories with an official shot (image/video with credit) – must be all stories except those with no_official; JSON parses; every shot "line" is found in its body; every story has headline_spoken and shots; no "ಮೂಲ" text in body; facts complete.
Also save a copy as `kannada/archive/bulletin_<YYYYMMDD>_am.json` (morning) or `_pm.json` (evening).


**Stock pictures are unreliable for abstract topics (QC on 30 Nov needed 4 extra renders):** Pixabay returned a foreign man at a laptop for every finance/market query, dollar notes for Indian money stories, bacon for "chip", a US flag for "Israel flag", Budapest for "Knesset", Central Park NY for "Freedom Park Bengaluru", chess pieces for Spanish politics. So, BEFORE the first render:
- money / markets / economy / company results / election seat counts → a bottom DATA STRIP of number blocks over a real picture (story["strips"], CHANNEL_RULES "NO FULL-SCREEN BOXED CARDS" – never a full-screen card) or "indian rupee notes"; never stock queries like "stock market", "trading screen", "finance", "investor".
- a foreign parliament, flag or landmark → our card or the country's official X/Government photo; never a stock query by the building's name.
- Bengaluru/Karnataka places → official X photos or plain Indian street/traffic queries with "need": ["india"]; never a stock query with a park/building name.
- QC every frame; a render that fails costs ~30 min – get the shots right first time so 06:00 is met.

## 5. Deliver = push
1. Attach the repo: mcp__claude-code-remote__add_repo (owner jpjaytheertha-hash, repo vijay-news-server, access push); `git clone --depth 5 https://github.com/jpjaytheertha-hash/vijay-news-server`.
2. Commit `kannada/bulletin.json`, the archive copy and any new `kannada/pictures/*`; `git pull --rebase` then push to main. The push starts the "Kannada bulletin render" workflow (~30–40 min). Voice: Sarvam "Chaitra" (approved human voice, CHANNEL_RULES 3); Puck second; Microsoft last.
3. Watch the run: `gh run list -R jpjaytheertha-hash/vijay-news-server -w "Kannada bulletin render" -L 1`, then poll its status. When it succeeds the render is in the release **`kannada-qc` – NOT on air**. Nothing reaches the live stream until you promote it after QC (step 6).

## 6. QC BEFORE air (Vijay, 29 Nov 17:13: "do not take it live without QC") – CHANNEL_RULES 1, 2a
1. Read `status.txt` from release **kannada-qc** (voice line, "SHOT MISSING", errors, duration 25–30 min).
2. Intro/outro words: print `intro` and `outro` from the pushed bulletin.json – greeting matches the edition (ಶುಭೋದಯ morning / ಶುಭ ಸಂಜೆ evening) and NO time-of-day words (ಬೆಳಗಿನ, ಬೆಳಗ್ಗೆ, ಸಂಜೆಯ, ರಾತ್ರಿಯ …) apart from the greeting; the same check on every headline_spoken and body (no "this morning" that goes stale). Fail → fix bulletin.json and push again.
3. Frames: get the kannada-qc bulletin.mp4 asset's signed URL (`gh api -H "Accept: application/octet-stream" repos/jpjaytheertha-hash/vijay-news-server/releases/assets/<id>` with `curl -sI` for the Location header) and grab frames with ffmpeg `-ss`: the intro (first 15 s), the start of each story (≥1 frame per story) plus a few caption frames; LOOK at every frame: right subject, place, people, sport; one caption line only; no boxes in number chips; credits right; nothing misleading or graphic; on-screen date is today.
4. Wrong → fix in `kannada/bulletin.json`, push again, QC the new render (at most 2 fix rounds).
4a. **Original-media QC per story (CHANNEL_RULES 0b, Vijay 1 Dec 17:55):** table per story – every shot's source/credit/what it shows, ≥2 original official shots, ≤1 stock shot and never stock for anything named (person, film, web series, team, company, place, event). Any failure → replace with the official original (or our card), re-render, QC again. A story with no original official media is dropped/replaced, not aired. Put the table in the promote QC note.
4b. **Voice check** (Vijay, 1 Dec 12:30): the render log must say `voice: gemini` (Puck): `gh run view <id> --log | grep "voice:"`. Sarvam (Chaitra) or Microsoft → do NOT promote; re-render after the Puck quota reset (13:30 IST) and say so in the notification.
5. **Only when everything passes**: `gh workflow run "Kannada promote to live" -R jpjaytheertha-hash/vijay-news-server -f qc="<what you checked>"`, wait for it to succeed, then after ~5 min open youtube.com/@VNNKannada/live: isLiveNow true, the live frame shows the new edition AND the LIVE | date | time IST strip. If QC never passes, do NOT promote – the previous edition stays on air; say so in the notification.

## NOTIFY
One PushNotification (load with ToolSearch): "VNN Kannada <morning/6 PM> edition: <3 headline keywords> — on air ✓ (<voice>, <n> stories, <min> min, QC fixes <n>) · X: <n> stories" or "— NOT on air: <exact reason>".
