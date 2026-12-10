# Kannada science part 1 - QC note, 10 Dec 2026 (render 1, commit 46eb533)
Result: render 1 NOT promoted (known flaws). Fixed in commit 60917f5, re-render running; QC repeated on it.
Technical: 1411 s (23.5 min), 1920x1080 25 fps yuv420p, voice f5 (no gemini/edge), loudness -14.5 LUFS (target about -16, LIMIT, within 2.5 dB).
Contact sheet (2 frames per chapter) looked at. Findings:
- S1 Roman: shot 4 (Canva telescope illustration) looks like the gold-mirror Webb telescope = wrong object. FIXED: removed, three real NASA images remain.
- S7 BepiColombo strip: "10 billion km" block clipped at the left edge. FIXED (shorter text).
- S12 coral strip "2 -> 3" and S20 "~105" drew missing-glyph boxes. FIXED (plain numbers).
- S16/S17 strips used "~" and "<": replaced by words/plain numbers.
- Label, topic chip, icon, credit, top scroller and bottom strip visible on all sampled frames; no black/frozen frames seen; text not over faces (no faces in programme).
- S5 headline text overlaps the pictogram's top icons (minor, LIMIT).
- Picture honesty: 8 of 22 stories use real official images (NASA x3, IISc TEM, UT Austin, UCLA diagram, ESA x2); the rest are VNN own schematics (credit "VNN graphics (symbolic)") or 2 Canva illustrations labelled "illustration". No real video clips (only VNN animations) = LIMIT.
- ASR/listen: no ASR tool in this environment (faster_whisper/whisper missing) = LIMIT, voice text unchanged from F5-cached clips; intro/outro text checked in script.
