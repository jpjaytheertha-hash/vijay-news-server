# Vijay News Kannada – edition task (morning 06:01 / evening 17:01 IST)

Since 29 Nov 2026 the Kannada channel (@VijayNewsKannada, owner Vijay) is rendered by GitHub Actions and streamed 24x7 by the Oracle server. **The Mac is no longer part of the pipeline** – never write to the Mac, never wait for the Mac's live.log. Work unattended; ask no questions.

## 0. Rulebook first
Read `kannada/CHANNEL_RULES.md` in this repository. Every rule there is STRICT and applies together with this file; where they differ, CHANNEL_RULES.md wins (story count, body length, shots per story, voice, layout, "never mention news sources", official pictures, number cards, viral story …).

## 1. Previous editions
Read `kannada/bulletin.json` (the edition on air) and the newest 1–2 files in `kannada/archive/`, so you do not repeat stories (a story may return only with a real new development), do not reuse the previous tech sub-topic, and do not cover the same film twice in a row.

## 2. X first (compulsory, ~10 min)
Load the Chrome tools in ONE ToolSearch call (tabs_context_mcp, tabs_create_mcp, navigate, get_page_text, computer, javascript_tool, tabs_close_mcp); tabs_context_mcp (createIfEmpty true); work in ONE new tab; close it when done. Vijay's Chrome is signed in to X (read only – never post, like, repost, follow, reply or open DMs; never sign in). Read posts since the previous edition from: x.com/blrcitytraffic, BlrCityPolice, DgpKarnataka, OfficialBMRCL, CMofKarnataka, siddaramaiah, DKShivakumar, PMOIndia, narendramodi, PIB_India, isro, RBI, and x.com/explore/tabs/trending (real news topics only). Check each account is the official one. News = advisories with real public impact (closures, diversions, Metro changes, safety warnings, official major arrests), official announcements (decisions, schemes, launches), and the most-discussed real news topic (confirmed by a reliable outlet). At least 2 stories from X when such posts exist. If Chrome does not answer after one retry, use WebSearch and say so in the notification.
**Official pictures/video** of those posts (and of every person, team, film, company, event named – CHANNEL_RULES 2): collect `pbs.twimg.com/media` image URLs (name=large) and `video.twimg.com` mp4 URLs with javascript_tool; use them as shots with the account as credit. Only official accounts; never news outlets, journalists, fans or private persons; no victims, minors, graphic content; accused persons' faces blurred (CHANNEL_RULES 2).

## 3. Research
WebSearch/WebFetch the day's news; confirm every fact in ≥2 reliable sources; write every line freshly in plain spoken Kannada (never copy wording). Story mix, count (about 26), length (75–110 words, 5–6 sentences) and order: CHANNEL_RULES.md section 4. Neutral politics; no unverified claims; no speculation about private persons.

## 4. Write `kannada/bulletin.json`
Structure (UTF-8 JSON):
```
{ "channel": "ವಿಜಯ್ ನ್ಯೂಸ್", "channel_en": "VIJAY NEWS", "byline": "A Vijaymelpal Production",
  "date_kn": "<Kannada month> <day>, <year> | <Kannada weekday>",
  "intro": "<greeting>, ವಿಜಯ್ ನ್ಯೂಸ್‌ಗೆ ಸ್ವಾಗತ. ರಾಜ್ಯ, ದೇಶ, ವಿದೇಶ, ಕ್ರೀಡೆ, ಸಿನಿಮಾ, ವಾಣಿಜ್ಯ ಮತ್ತು ತಂತ್ರಜ್ಞಾನ ಲೋಕದ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು ಇಲ್ಲಿವೆ.",
  "outro": "ಇವು ಈಗಿನ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು. ಇತ್ತೀಚಿನ ಸುದ್ದಿಗಳೊಂದಿಗೆ ಶೀಘ್ರದಲ್ಲೇ ಮತ್ತೆ ಬರುತ್ತೇವೆ. ವಿಜಯ್ ನ್ಯೂಸ್ ನೋಡುತ್ತಿರಿ. ನಮಸ್ಕಾರ.",
  "stories": [ { "section", "tag", "place", "headline" (≤45 chars, on screen), "headline_spoken" (one complete spoken sentence, numbers as words),
                "stat" (≤5 chars), "stat_label", "icon", "facts" [3], "source" (our record only – never shown or spoken),
                "body" (spoken script, numbers/dates as words), "shots" [ {"line": "<first 3–5 words of the sentence, verbatim from body>",
                "query": "<English stock search>" | "image": "<https URL or pictures/<file>>", "credit": "<official owner> (ಎಕ್ಸ್)",
                "need": [...], "place": true, "textimg": true for posters/press notes } ],
                "image_query", "image_queries" [2], "place_query" } ] }
```
Greeting: morning edition "ಶುಭೋದಯ" (it is switched to "ನಮಸ್ಕಾರ" at 11:00 by a separate task); evening edition "ಶುಭ ಸಂಜೆ". No spoken date or weekday in the intro. Never "subscribe", never "ಮತ್ತೆ ಸಿಗೋಣ", never bulletin times. Prices: ಏರಿಕೆ/ಇಳಿಕೆ. On-screen text: ರೂ. not ₹.
Shots: one per sentence, matching WHO/WHAT/WHERE (CHANNEL_RULES 2, 2a checklist). Official media first; then our own number graphics (make them ONLY with `kannada/gfx_cards.py` card(), save in `kannada/pictures/vn_<topic>.jpg`, look at each); then Pixabay stock queries; then AI pictures (Canva, at most a few, labelled automatically). A picture you download (official photo/video, AI export) goes into `kannada/pictures/<source>_<topic>.<ext>` in the repo and the shot uses `"image": "pictures/<file>"`.
**Official pictures are compulsory (CHANNEL_RULES 2f):** before writing shots, for EVERY story list the people, bodies, events and products in it and search X (Latest, `from:<official handle> <keyword>`, `filter:images`/`filter:videos`) and the official websites for their own photos/videos. Every story needs ≥1 official shot (named person on the line that names them; fresh event video on the event lines), otherwise `"no_official": "<accounts checked>"`. Then the whole-bulletin pass: print a table story → sentences → shots and fix anything that only matches a word.
Validate with python3: count stories with an official shot (image/video with credit) – must be all stories except those with no_official; JSON parses; every shot "line" is found in its body; every story has headline_spoken and shots; no "ಮೂಲ" text in body; facts complete.
Also save a copy as `kannada/archive/bulletin_<YYYYMMDD>_am.json` (morning) or `_pm.json` (evening).

## 5. Deliver = push
1. Attach the repo: mcp__claude-code-remote__add_repo (owner jpjaytheertha-hash, repo vijay-news-server, access push); `git clone --depth 5 https://github.com/jpjaytheertha-hash/vijay-news-server`.
2. Commit `kannada/bulletin.json`, the archive copy and any new `kannada/pictures/*`; `git pull --rebase` then push to main. The push starts the "Kannada bulletin render" workflow (~30–40 min). Voice: Sarvam "Chaitra" (approved human voice, CHANNEL_RULES 3); Puck second; Microsoft last.
3. Watch the run: `gh run list -R jpjaytheertha-hash/vijay-news-server -w "Kannada bulletin render" -L 1`, then poll its status. When it succeeds the release `kannada-live` has the new `bulletin.mp4` and `status.txt`; the Oracle server picks it up within ~3 min (no action needed).

## 6. QC on the published render (CHANNEL_RULES 1, 2a)
Read `status.txt` from the release (voice line, "SHOT MISSING", errors, duration 25–30 min). Get the asset's signed URL (`gh api -H "Accept: application/octet-stream" repos/jpjaytheertha-hash/vijay-news-server/releases/assets/<id>` with `curl -sI` for the Location header) and grab frames with ffmpeg `-ss` at the start of each story (≥1 frame per story plus a few caption frames); LOOK at every frame: right subject, place, people, sport; one caption line only; no boxes in number chips; credits right; nothing misleading or graphic.
Wrong frame → fix that shot in `kannada/bulletin.json` (query/need/official image/our graphic, or drop it), push again (at most 2 fix rounds). If the voice line says Microsoft, say so in the notification (Sarvam credit may be used up – Vijay adds credit at Sarvam Billing).

## NOTIFY
One PushNotification (load with ToolSearch): "Vijay News Kannada <morning/6 PM> edition: <3 headline keywords> — on air ✓ (<voice>, <n> stories, <min> min, QC fixes <n>) · X: <n> stories" or "— NOT on air: <exact reason>".
