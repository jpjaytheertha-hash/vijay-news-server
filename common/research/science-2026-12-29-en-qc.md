# English science 29 Dec 2026, part 1 of 1: render-level QC (written 20:15 IST)
Render run 52515535381 (commit 95be3ed). science1.mp4 uploaded to english-live 14:38 UTC (1.44 GB). qc.py segment mode: PASS (length 23.4 min, 1920x1080 25 fps, -17.2 dB, 21 stories, shot plan, real picture in every story, proofs for stories without video). First attempt (commit ab5fc52) was HELD by qc.py: one shot per sentence (6 max), real picture per story, video proofs; fixed and re-pushed.
Contact sheet (qc_sheet.jpg, LOOKED at): label "National and International News", topic chip, icon, credit line, headline band, scroller and strips are present on real-media frames; number cards/strips show over pictures, not full-screen boxed cards.
## Per-chapter notes
- 1 Hera, 3 Gaganyaan, 11 MoonFall, 9 forest, 18 NGC 7027: OK (real ESA/ISRO/NASA pictures and clips; file footage labelled).
- 4, 5, 10, 13, 15, 19, 20: OK (CDC/NIAID/iNaturalist/FWS file pictures, labelled); 21 IIT Kanpur press photos OK.
- 2, 6, 7, 8, 12, 14, 16, 17: PROBLEM (LIMIT). No study picture exists, so the shot plan uses institution logos/campus pictures (Harvard Yard, Penn State lion, Gallant Lab card, CAS, DKFZ, Sophia, Penn) plus two VNN cards. Logos are shown big and cropped over a blurred fill (DKFZ, Penn, Sophia, CAS fill the frame with cut-off letters) - looks poor. Story 12 (PFAS paints) uses the US EPA logo, which is NOT the study's institution (Buffalo site refuses automated access): wrong-subject risk.
- 5 of 21 stories have a real video (gate minimum met); the other 16 carry YouTube-search proofs in video_checked.
## Voice (gate 4)
render status: "Kore clone voice incomplete (43 of 44 clips missing) - usual voices"; "done science1.mp4 1390.0s voice: edge" = Neerja fallback, not the F5 Puck clone. ASR/listening of first/last 30 s, numbers, first "A I" and intro/outro NOT done (no ASR tool here; download of the mp4 was cut short). tts.normalize unit-checked for the new PRON words only.
