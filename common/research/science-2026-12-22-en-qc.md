# English science 22 Dec 2026 - QC note (run 07:52 IST, writer: cloud routine)
Result: part 1 (22 stories) rendered 23.3 min, but english/qc.py (segment mode) = **QC HOLD, not published** (run 50957885318). Nothing of today's set is on air.
Pre-render science_gate.py: PASS (0 fail, 0 warn). Render-level look/ASR QC (gates 3-4) NOT done: part was held before publish.

## qc.py FAILs (exact)
1. story 3 (smart glass): body word "reported" (qc bans it) -> reword "not yet announced".
2. story 10 (sevabertinib): sources_checked has no comma/slash/and separator -> qc counts 1 source.
3. one shot per sentence (min(sentences,6) planned shots): stories 4, 6, 8, 10, 12, 17, 18, 19, 21. Needs >= 2 distinct real pictures per 6+ sentence story (science_gate caps one picture at 3 uses). Single-picture stories: cxcr4, sevabertinib, perovskite, bat, mice, neurons, coral.
4. zero-exceptions video rule: 16 of 22 stories have no real video: 2 saskemycin, 3 smart glass, 4 HH70, 6 CXCR4, 8 ice-age DNA, 10 sevabertinib, 11 silicon spins, 12 Kumamoto, 14 PFAS... (qc story numbers: 2,3,4,6,8,10,11,12,13,14,16,17,18,19,20,21). No official video could be fetched: YouTube bot-blocked, X timelines/search unavailable from the cloud (api.fxtwitter only resolves known status ids), EurekAlert/Wikimedia rate-limited. No "proof none exists" was written - an access failure is not proof (video_proof.py).
5. stale story: shrew (22) "same headline since 19 Dec" - carried item, qc wants a genuinely new development or drop.

## What is ready / reusable
english/science_1.json + archive copy (pushed 76adea5), 52 real official media files in english/pictures/sci22p1_* (credits in the json), PRON additions in tts.py, voice clips cached by the workflow. Real video present in 6 stories: Webb (JADES, file footage), honeybee (NASA, file footage), Chandra (file footage), SLIM (JAXA animation), Dragonfly (NASA animation), shrew (CU Boulder).
## Fix plan (needs a Mac/Chrome run)
Find the official X/YouTube clip for each video-less story (@McMasterU, @CeNS_Bangalore/@PIB_India, @EnergySingular, @UCRiverside, @RiceUniversity, @GladstoneInst, @NJIT, @MDAnderson, @UofR, @UTokyo_News_en, @TheCrick, @kaistpr, @UHManoa ...), add a 2nd picture to the single-picture stories, apply fixes 1-2, drop or refresh shrew, re-push, then do the gate 3-4 look/ASR QC.
