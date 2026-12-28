# English science 27 Dec 2026 - part 1 of 1 PUSHED, RENDER NOT YET RUN (status written 10:05 IST)
english/science_1.json pushed to main at commit 28c17cc (04:05 UTC). Workflow "English National and International (science) bulletin render" run 52054424098 was still QUEUED after 60 minutes (runners busy with Kannada renders), so there is NO ffprobe length, NO chapter times and NO render-level QC yet. Stories: 24 (desk had 25; item 6 atrial fibrillation exercise trial dropped: no picture could be obtained). Spoken words 2916 (gate minimum 2900: about 21 min at normal pace; qc.py length check is the real test).
Gate results: gate1 PASS (science_gate: 0 fail; 9 warns are acronym/name tokens now covered by new english/tts.py PRON entries: DAVINCI, VERITAS, EnVision, MOSAiC, AIST, NIT, McDermid, McGovern, SHANK) | gate2 LIMIT (see below) | gate3 NOT DONE (render queued) | gate4 NOT DONE | gate5 NOT DONE.
Gate 2 LIMIT, honest list for Vijay:
- Only 6 of 24 stories carry a video clip (gate minimum 6): IISc, whales, polaritons, IIT Guwahati, Venus, SHANK3. Four of those are NASA animations or NASA/Commons File footage, not footage of the work itself.
- Wikimedia Commons rate-limited this cloud IP (HTTP 429) for most of the run and YouTube refuses downloads, so many stories use labelled File pictures. No picture of the actual lab/device exists for: IISc, red mud, plastic-to-vitamins, nylon, brain, hyrax, NIT Rourkela device, Dholavira (site photo only), bubble blade (charts only), AIST (small crop).
- Licence not stated by the owner (ask before any YouTube upload): Rigshospitalet/ku.dk photos (story 15), AWI photos (11), Michigan fingertip photo (6), NITech figures (20), NIT Rourkela gallery pictures (24), MIT News images (4 stories, MIT non-commercial terms with credit), iNaturalist CC-BY hyrax photos (22).
- Provisional single-report stories (desk note): IIT Guwahati (7), marsh (18), Dholavira (19), hyrax (22), NIT Rourkela (24). India share: 4 of 24 (IISc, IIT Guwahati, Dholavira, NIT Rourkela).
- Story 21 blade diagram is 472 px wide; story 6 fingertip picture 672 px; shown whole over blurred fill.
Headlines:
- S1: Bengaluru lab recreates a cosmic hammer blow that turns space dust into football-shaped carbon cages
- S2: One eye injection kept dim-light vision about a hundred times better three years on, in an inherited childhood blindness
- S3: A waste heap treated as a mine: an American laboratory pulls rare earths and scandium out of aluminium's toxic red mud
- S4: Humpback whales went from none to over a hundred and fifty as warming seas draw thousands of whales to East Greenland
- S5: Physicists read an atom's quantum state without shining light on it, a step towards faster quantum computers
- S6: A soft robot fingertip that feels a touch lighter than a paperclip, yet can handle a strawberry
- S7: IIT Guwahati adds a third factor to a classic river model so it can count melting glaciers and pumped groundwater
- S8: Monthly blood swaps cut emergencies in high-risk sickle cell patients, but need specialist machines and plenty of matched blood
- S9: Scientists cook rocks for sixty days in a Venus-like chamber to find minerals that could hold water's ancient story
- S10: Chinese chemists make a key nylon ingredient with water and electricity, avoiding a potent greenhouse gas
- S11: A thin pantry of tiny animals lives just under Arctic sea ice, even through the polar night
- S12: Making fertiliser's key ingredient with electricity: MIT finds many safer liquids can do the job
- S13: A signal a thousand times longer than a spike may let adult brains learn from just a few experiences
- S14: Plastic bag in, vitamin out: engineers turn plastic waste into vitamin B two, beta-carotene and a protein
- S15: A simple antibiotic rinse saved implants in breast reconstruction, a large Danish trial finds
- S16: A hidden world beyond Neptune? Computer models point to a planet up to twice Earth's mass
- S17: Controlling tiny amounts of oxygen turns waste heat into electricity at six percent efficiency
- S18: Rising seas turned twenty-five thousand acres of Atlantic coast farmland into marsh in four decades
- S19: Sand layers hint that a seasonal river once gave the Harappan city Dholavira a road towards the sea
- S20: A mixing blade that builds its own bubble trap removes trapped air without a separate step
- S21: A gene therapy improves behaviour in animal models of a rare autism-linked disorder
- S22: An elephant's small cousin on Zanzibar may be its own species, and fewer than two hundred are left
- S23: A building skin lighter than paper: a seaweed-fibre dome that dissolves in water and can be reused
- S24: Students at NIT Rourkela help build a patented device that lifts elderly people from a chair and walks with them
NEXT STEP when the render finishes: qc.py length 20-30 min, contact sheet look, ASR of first/last 30 s and numbers, fill chapter start times here.
