# English National and International News, part 1 - render-level QC, 10 Dec 2026

Render: commit 5e629d1 (run 48575158253), science1.mp4 1455.6 s (24.3 min), 1920x1080 25 fps, 8219 kbps, -17.0 dB. qc.py: **QC PASS**.
First render (commit 811ce37) was QC HOLD (shots per sentence, "reported", sources split, stale Tata headline); fixed in 5e629d1.

## Gate results
| Gate | Result | Evidence |
|---|---|---|
| 1 script/data | PASS | science_gate.py PASS, 0 fail 0 warn; qc.py: 23 stories, 2+ sources each, no spoken date, one planned shot per sentence (up to 6) |
| 2 media truth | PASS with LIMITs | see below; every shot credited and labelled (File photo / File footage / Illustration); 0 Pixabay, 0 AI in the QC audit |
| 3 on-screen | PASS with LIMIT | contact sheet looked at (2 frames per chapter): chip, label, credit, headline band, scroller present; no stock backdrop behind stories 11 and 17 after the fix; no blur patch on story 22. LIMIT: English renderer draws no data strips |
| 4 voice | **FAIL (open)** | status.txt: "Kore clone voice incomplete (1 of 48 clips missing: ['outro']) - usual voices"; "done science1.mp4 1455.6s voice: edge". The whole part is voiced by the Microsoft Neerja fallback, not the F5 Puck clone. ASR/listening of first/last 30 s NOT done (the file is 1.8 GB; not downloaded in this run) |
| 5 on air | NOT checked | no live-stream route from this run, so no real live frame was looked at |

## Cause of the voice fallback (not in the script)
english-science.yml sets VN_OUTRO for the render job only. The voiceplan job (features/f5_voice.py plan) does not, so it plans the default regular-bulletin outro clip, while the render asks for the science outro ("That was National and International News from VNN...") and finds no clip -> whole part falls back to edge. Fix = add the same VN_OUTRO env to the voiceplan job (one line), then re-dispatch the workflow with force=1. Patch saved in common/research/science-2026-12-10-en-voiceplan-outro.patch. I tried to push it and dispatch the re-render; the session's permission check refused the workflow edit and dispatch, so it was NOT applied. Needs the owner.

## Per-chapter picture note (frames seen on the sheet)
1 Roman: real NASA collage, NASA clip (File footage), galactic-centre and Orion crops - OK.
2 IISc: real TEM panel + VNN animation (Illustration) - OK (blur filter ran, no faces).
3 pulse charging: UT Austin coin-cell photo + schematic - OK.
4 Sargassum: UvA aerial photo + sinking animation - OK.
5 moth: two CC silk-moth photos (File photo) - OK; no drone picture exists.
6 BepiColombo: ESA artwork (File artwork) + orbit animation - OK.
7 RAS pill: Canva schematic (Illustration) + fact cards over it - OK.
8 coral: related-species photo + reef illustration, labelled - OK.
9 niobium: chip-wiring file photo (CC0) with fact cards; photo carries small die annotations - LIMIT.
10 ICMR: VNN pictogram; numbers per ICMR page, report PDF not opened - LIMIT.
11 humid heat: VNN sun/humid-air illustration + fact cards (the first render drew a stock Indian-flag skyline; fixed).
12 lithium SEI: UCLA diagram + schematic - OK.
13 gharial: two species photos + count bars - OK.
14 BP: two CC photos of a blood-pressure check (generic, labelled File photo) - LIMIT (generic, not the study).
15 IISc drone: VNN schematic only - LIMIT (no lab picture released).
16 Devasthal: two CC telescope photos + cards - OK; primary page not found.
17 HER2: VNN spine schematic + cards (first render drew a stock photo of a woman; fixed).
18-21 dugong, BRP/mouse, palm (related genus), manta: CC file photos, labelled - OK / related-species LIMITs.
22 Nobel: Concert Hall photos + cards with names as on nobelprize.org - OK.
23 Tata: Taj Mahal Palace and IISc building photos + winner cards; primary page not opened - LIMIT.

## Other limits
- Scripts average about 139 words, above the 80-120 guide: the gate needs >= 2900 words and only 23 stories were cleared.
- 23 stories (not 26); one part only (needs >= 66 / 44 items for more parts).
- Item 11 (Devasthal), 9 (Tata), 6 (coral), 15 (humid heat), 21 (niobium), 4 (ICMR): primary pages not opened (research desk CHECK items); scripts keep to the desk's facts.
