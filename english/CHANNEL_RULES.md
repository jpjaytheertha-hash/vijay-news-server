# Vijay News English — Channel Rules (STRICT, ONE PACKAGE)

Taken over from the Vijay News Kannada rulebook on 28 Nov 2026 (Vijay: "bring all the strict rules there in the kannada channel to this channel too and have a qc in place"; "get all the rule book from the project Vijay News Kannada and just change the script to english and audio to english. and news coverage should be national and international at india level and international level news").

**Every rule here is STRICT and mandatory, and all of them apply together as ONE package.** No bulletin, promo, Short, card, reel, image or fix goes out if it breaks one, and no Claude session or scheduled task may skip or relax a rule. If a task prompt (`TASK_PROMPT.md`) and this file disagree, THIS FILE WINS. A rule changes only when Vijay asks.

**Deliver, don't explain.** When something is blocked (no stock clip, a login wall, a cooldown, a video only as a stream, faces in footage), find the next way and finish: another official source, our own graphic, an AI picture, a different angle of the same keyword. Report a limit only when no way exists, with the exact cause and what was done instead.

**Kept separate from Kannada:** own folder (`english/` in the repo, `VijayNews/English/` on the Mac), own keys, own release (`english-live`), own stream service (`vijaynews-stream@english`), own channel (@VijayNewsEnglish, UCxjASXuE7XMOMKaCPmML0Cw). Never touch the Kannada files from English work.

## 0. Change control
- **Once the news is running fine, do not change it.** Only fix what Vijay reports, or a clear break (wrong visuals, a voice glitch, the stream down).
- **Never change without asking Vijay first:** music (`audio2/`), the end card ("A VIJAY MELPAL PRODUCTION"), the voice, the layout.
- **Work from one chat at a time.** Log every change in the commit message (the repo history is the change log).
- **A change is "done" only when it is ON AIR.** After every requested change: say which edition is on air now and what it does NOT yet have; get the fixed edition QC'd and on air; confirm on the live stream (Studio preview / frame check) before saying "done".
- Re-render only for real fixes; batch fixes into one render.

## 1. QC before publishing (automatic gate – `qc.py`, workflow step "QC")
Every render is checked before it is published. A **FAIL holds the render** (it is not uploaded; the last good bulletin stays on air). The report `qc_report.txt` and a contact sheet `qc_sheet.jpg` (one frame every 20 s) are uploaded to the `english-live` release after every render.
- FAIL: video missing/short; not 1920x1080 25 fps; no audible voice; any non-English script in English text; asking to subscribe / like / share / press the bell; "morning and evening", "twice a day", bulletin times; "first/only AI channel" claims; "see you again"; a story not checked in 2 sources (`sources_checked`); a news outlet named or "reported" attribution anywhere said or shown; a story without a place; a spoken date or weekday; no NATIONAL or no INTERNATIONAL story; a foreign place clip on an Indian story.
- WARN (published, reviewed): length outside 25–30 min; fewer than ~26 stories; a story without a clip/photo; bitrate under 9 Mbps.
- A human (Claude in a chat, or Vijay) also looks at `qc_sheet.jpg` with the shot checklist (2a) whenever a new edition is made, and sends Vijay a pointer-wise report (PASS / FIXED / LIMIT, story number) when he asks.

## 2. Visuals: think like a news editor, one shot per line
- **The script and the pictures must match** (Vijay, 28 Nov 15:18): one shot per sentence, planned in bulletin.json `shots` (`line` = the sentence's first words, `query` + `need` for stock, or `image` + `credit` for an official picture); each clip starts when its line is read (`MultiBRoll` start points). QC fails a story whose sentences have no planned shot and lists every SHOT MISSING.
- One shot per sentence (or part of a long sentence), 2–6 shots per story, each showing that line's WHO, WHAT and WHERE (city, state, country).
- Mix the kinds: moving video, numbers graphic, real photo of the person named, scene of the people affected. Never a generic filler.
- **Indian stories LOOK Indian:** Indian banks, rupee notes, Indian streets, Indian people. Never dollars, foreign flags or foreign cities on an Indian story (`pixabay_vis.py` India-strict pass). The story's PLACE decides the place clip (an India-vs-China match in Bhopal never gets Shanghai).
- **Show WHO is in the sentence:** police → Indian police in khaki; court → court building; health → Indian doctors/hospital; school → Indian classroom; farmers → Indian fields; sport → that sport, Indian players for Indian teams; weather → the actual weather. A landmark is one shot, never the whole story.
- **Real people and real events get the ORIGINAL official image/video first**, credited: PIB (@PIB_India), PMO (@PMOIndia), MEA (@MEAIndia), President's Secretariat (@rashtrapatibhvn), Sansad TV, ministries, RBI/SEBI, ISRO, federations (BCCI, Hockey India, SAI Media…), film production houses, company newsrooms, foreign governments' official handles for international stories. Stock or AI only when no official image exists.
- **Keyword-by-keyword asset plan for EVERY story:** list every keyword (person, organisation, BOTH teams, place, event, object, number) and for each use, in order: its own official account/website → our own number graphic → matching stock (topic + geography) → an AI picture for exactly that keyword and place. Every named thing gets its own image on the line where it is named. Events get the organiser's own photos/videos.
- Accused persons' faces are blurred; victims, minors and anything graphic are never shown.
- **Story-number card before each story** (Vijay, 29 Nov 05:53, same as the Kannada channel): the number small at the TOP LEFT with the section beside it; the headline in the BIGGEST letters that fit (132 px, down to 84 px only for very long headlines, up to 3 lines across 1700 px); tag • place at the bottom. Easy to read on a phone.
- **One caption at a time, the words being read** (Vijay, 29 Nov 2026: "when playing descriptive news pointers the text lines are blocking the image and videos behind. So show one line at a time so that we show the image or video behind full. Show the text what the audio reads. Make it a rule."): on every full-screen story picture the headline shows only for the first ~4 s, then shrinks to a small tag • place chip; after that the story is captioned – ONE caption LINE at a time (Vijay, 29 Nov 06:33: "make one text line at a time, so that behind the image or video can be seen full, do not block, anyways we have audio reading everything") – the words being read right now, a single line on a slim dark band at the bottom; long sentences are split into evenly balanced single lines, each timed to the voice. No stacked fact boxes over the picture (`make_bulletin.py caption_plan`, `VN_CAPTIONS`).
- **Headline rundown background = that story's own real clip** (`make_bulletin.py roll_video`).
- **No front text over a picture that has its own text** (posters, press notes: `"textimg": true`).
- **Photo framing:** every still is shown whole (contain-fit over a blurred fill); the main person's face is never cut.

### 2a. Shot checklist (before generating and again at QC; any "no" → replace or drop)
1. Why does it exist? 2. Relevant? 3. Right place (India looks Indian; foreign stories show that country)? 4. Accurate (numbers in 2 sources; old photo labelled "File photo")? 5. Legal (approved source, correct credit)? 6. Clean (no other channel's logos/tickers, no garbled text, no real person in AI, nothing graphic)? 7. Labelled right ("AI illustrative visual", "Representative visual • Pixabay", "Photo: <source>", "Vijay News Graphics")?

### 2b. Sources, in this order (free and legal only)
1. Official photos/video from government, ministry, police, civic, federation, company and film handles/websites, credited "<account> (X)" / "Photo: <body>". Never other news channels, papers, journalists, influencers, fan or private accounts.
2. Our own explainer graphics for numbers, prices, counts, comparisons.
3. Pixabay stock: topic tags must match; real camera footage only (no cartoons/3D/abstract); landmark shots need the place name in tags.
4. AI pictures/video when stock has nothing relevant: realistic, labelled "AI illustrative visual", no brand logos; our logo added by us exactly as it is.

### 2c. Promo
- Order: (AI presenter, when Vijay's Gemini clips exist) → Indian tricolour / INDIA | WORLD | BUSINESS over an Indian landmark → verified news over Parliament / Rashtrapati Bhavan → checked across many sources, then written in our own words → fully AI 24x7 over an Indian city → 100% AI → call to action (@VijayNewsEnglish) → Vijay News office walkthrough (`branding/office_walkthrough_en.mp4`) → end card ("A VIJAY MELPAL PRODUCTION").
- Backgrounds: real full-HD footage (Indian flag, Parliament, landmarks), fetched at render time (nothing extra stored).
- Never say or show "morning and evening", "twice a day" or bulletin times anywhere.

### 2e. Earthen Hues wish card (a friend's good wishes, NOT a paid ad – no "Advertisement" label)
- Vijay, 29 Nov: "before a new news segment starts add a slide saying 'wishing Vijay News all the best by Lake Botanica Villa Plots by Earthenhues estates' – add audio also to this card."
- **Once in ~30 minutes, not inside the bulletin** (Vijay, 29 Nov 07:15: "the earthenhues card is appearing repeatedly, it should appear once in 30 min"): the card is rendered alone as `wish.mp4` (`VN_WISH_ONLY=1`, ~8 s: real Lake Botanica drone photo `english/sponsor/lake_botanica_wish_bg.jpg`, Earthen Hues' own logo, the wish text, sting + bed, the spoken line `english/sponsor/earthenhues_wish_voice.wav` in Puck) and the stream server plays it ONCE per ~30-minute cycle (bulletin, promo, bulletin, promo 2 … ≈ 28–30 min, then the card). `VN_WISH_IN_BULLETIN=1` would bring back the old per-section card.
- Earthen Hues promo videos (about 30 s, real drone footage; Puck / Neerja / Prabhat versions): Mac `Desktop/earthenhues/earthenhues drone shots/_promo/`. Voice job: `.github/workflows/earthenhues-voice.yml` (release `earthenhues-voice`).

### 2d. Branding, LIVE label, date and time, news strip
- "English" appears ONCE near the logo: the gold ENGLISH edition tag centred under VIJAY NEWS between hairline rules (`brand.wordmark`). Under it: "● LIVE 24x7" and the tagline "India & the World • Accurate. Verified. Fast."; the handle @VijayNewsEnglish only on end cards, small.
- Bottom-left strip (Vijay, 28 Nov 18:49, like the Kannada channel): red "LIVE" | date (dd-mm-yyyy, IST) | "INDIA & WORLD NEWS 24x7".
- **The date changes at midnight** (Vijay, 29 Nov 00:07: "The date didn't change at 00:01"): a MIDNIGHT EDITION renders every night at 23:35 IST with tomorrow's date (workflow schedule); the stream server downloads it early, holds it (`bulletin_date.txt`) and switches it in within ~1 minute of 00:00.
- **Live time** (same message: "also time is not displaying"): a ticking clock needs the stream to be re-encoded with the clock drawn in, which the free micro server cannot do. Plan: move the English stream to Oracle's free Ampere A1 server (4 cores, ₹0) and draw "LIVE | date | hh:mm AM/PM IST" live, exactly like the Kannada Mac; until then the strip shows the date only (a frozen time would be wrong).
- The top-right corner stays clear; never bake a fixed date anywhere else.
- **The headline strip scrolls smoothly** (Vijay, 28 Nov 15:30: "breaking n cuts, strain to eyes"): exactly 5 px every frame (125 px/s, `TICK_PX`), never a fractional speed.

## 3. Voice: human Indian-English reading
- Voice chosen by Vijay (28 Nov): Microsoft **en-IN-NeerjaExpressiveNeural**, rate **+10%**. A Google Gemini voice is used only with the English channel's OWN key (`GEMINI_EN_KEY` secret, typed by Vijay, added 29 Nov) – never the Kannada key. The render workflow pins `VN_TTS: edge`, so the bulletin stays on Neerja; the English key is used only for the Earthen Hues pieces until Vijay asks to switch the bulletin to Puck.
- Announcements slightly above the music (voice gain 1.3, music bed 0.18).
- Flow: spoken English, short sentences, one idea each, natural connectors; complete spoken headlines (`headline_spoken`); numbers and dates as words; ₹ → "rupees", Rs → "rupees", PM/CM spelled out by `tts.normalize()`.
- **No spoken date or weekday** (the loop runs past midnight): `spoken_intro()` drops any intro sentence with a month or weekday.
- The outro says "Keep watching Vijay News" once.
- **Say and show "Vijay News", never "Vijay News English"** (Vijay, 29 Nov: "dont say 'Vijay news english' just say 'Vijay News'" – news, promos, Shorts, cards). The gold ENGLISH edition tag under the logo and the handle @VijayNewsEnglish stay as they are.
- Every word Vijay reports as mispronounced gets a permanent fix the same day (`tts.normalize`) and is listed here.

## 4. Content: India-level national + international
- **Bulletin length 25–30 minutes, about 26 stories:** 6 national, 6 international, 3 business/markets, 3 sport, 2 cinema, 4 tech (AI, digital platforms, IT/startups, gadgets), **1–2 education & science** (tag `EDUCATION` or `SCIENCE`), 1 viral people story (last).
- **Education & science for students** (Vijay, 29 Nov 2026: "add 1 or 2 news topic around education, science. It should help students watching the news. Like any achievement, research, innovation"): every bulletin carries 1–2 such stories – a student's or young researcher's achievement, an Indian research result, an innovation, a space/science milestone, a useful exam/scholarship update. Explain it simply (what it is, why it matters, what a student can learn from it); same 2-source check. QC warns when an edition has none. Each body 75–110 words, 5–6 sentences (why it matters, a figure, the reaction, what happens next) – never padding.
- **Never name a news source** (Vijay, 28 Nov 15:26: "do not mention news sources, you may refer from multiple sources but do not mention the source, only for images and video you mention, you have to rewrite the news after you refer many sources"). Check every story in **at least 2 reliable sources** (kept only in bulletin.json `sources_checked`, never shown or spoken), then REWRITE it completely in our own words – no "Reuters reported", no "Source:" line, no outlet names. Newsmakers may still be quoted ("says Piyush Goyal", "the ministry said"). Credits stay ONLY for pictures and video ("Photo: PIB (X)", "Representative visual • Pixabay"). A story that can't be confirmed in 2 sources is dropped. A trending post is a lead, not a source. Neutral politics; empathy for workers, women and farmers.
- Market wording: "rose / fell / gained / lost", with the exact figures checked at the close.
- Sport scores refreshed right before the render; a match in progress is reported as "at the time of this report".
- X check of official handles (PIB, PMO, MEA, ministries, police, federations) is compulsory.
- Never ask viewers to subscribe; never "see you again"; say "fully AI-produced", never "India's first AI channel".
- Shorts: one story each; upload only to @VijayNewsEnglish.

## 4a. Editions, trending and BREAKING (Vijay, 29 Nov 06:18)
- **3 editions a day: 07:21, 13:21, 18:21 IST** (written in the Claude chat that has the repo attached; each edition books the next) + the 23:35 midnight edition (date only). "Not many changes – 1 or 2 new additions is also fine, add quality news, no junk": an edition keeps the still-current stories and adds/updates only what is genuinely new and important; never filler to reach a count.
- **X trending check every edition** ("check twitter x for most tweeted, talked topics by most people, india and global, and add that to the breaking news … like the Murugan Karthigai Deepam story we missed"): in Chrome (Vijay's logged-in X account) open Explore → Trending (India) and the worldwide trends, plus the "News" tab. Any topic that is (a) trending widely, (b) a real event, (c) confirmed in 2 reliable sources → a **BREAKING** story (tag `BREAKING`, section "Breaking News"), placed FIRST. Neutral wording on religious/political topics; no rumours, no communal framing, no unverified claims.
- **X pictures and videos** ("use my x account logged in chrome, download videos, images and use"): standing approval to use photos/videos from OFFICIAL or VERIFIED accounts of the people/organisations in the story (government, ministries, police, courts' official handles, temple/organiser accounts, federations, ministers, companies), credited "<account> (X)". Get the mp4 via `https://cdn.syndication.twimg.com/tweet-result?id=<post id>&token=x` (mediaDetails → video_info → best mp4 variant) or the image URL (pbs.twimg.com …?name=large) and put it in the story's shot as `{"line": …, "image": "<url>", "credit": "<account> (X)"}` – the cloud render downloads it. Fan, private, influencer and other news channels' posts are LEADS only – never their footage. Accused persons' faces blurred; victims/minors/graphic content never shown.

## 5. Safety
- No passwords, stream keys, API keys or payments by Claude – Vijay types them. Oracle Cloud stays ₹0 (never Pay As You Go).
- Keep the same live URL: never leave the feed down; the server restarts the stream by itself (`server/stream.sh`). Share youtube.com/@VijayNewsEnglish/live.
