# TECH / AI / ROBOTICS / ENERGY research notes (lane C), 14 Dec 2026
Scope: 3 items meet the bar (primary page opened + second named source + 2 or more real pictures). 2 more are CONDITIONAL (good, verified, but only 1 usable picture; see end). No India item found. MIT image licence: CC BY-NC-ND, credit line required, crop only (no edits). MIT "Getty" press images are illustrations: labelled as such, use only as filler.
Tool notes: Wikimedia (API and upload.wikimedia.org) returned HTTP 429 for the whole session; Cloudflare blocked news.stanford.edu images, ox.ac.uk, rice.edu, techxplore. NASA SVS and Nature/Springer figure hosts worked.

## 1. dcnox (ENERGY / AI) - Satellite spots air pollution from one of the biggest AI data centres
Title: A NASA satellite sees nitrogen-oxide pollution from an AI data centre's gas turbines
Facts:
1. MIT aerospace engineers (Daniel Varon, Kevin Gauld) with the non-profit Carbon Mapper (Nicholas Balasus, Daniel Cusworth) used NASA's TEMPO air-quality satellite to measure nitrogen oxide (NOx) from the SpaceX/xAI "Colossus 2" data centre power plant (Memphis area, USA). MIT says it is the first time satellite data has been used to quantify a data centre's emissions.
2. TEMPO sits in geostationary orbit, launched April 2023, and measures NOx, ozone and other gases every hour over North America. Each reading covers about 4 square kilometres, so the team averaged readings over two-week periods and corrected for wind.
3. Study window August 2025 to August 2026. No emissions were visible while it was built; the first plume appeared in late 2025; the facility started operating in January 2026 and the signal rose steadily to August 2026.
4. Average emission rate about 870 kg of NOx per hour (peak 1,250 kg/h in August 2026), about 19 times higher than expected for turbines with standard emission controls.
5. Method check: the same satellite method was run on 7 US power plants whose chimney-monitor data is public, and calibrated against them.
6. As of July 2026, 14 of 69 turbines had been fitted with selective catalytic reduction (SCR), which can remove more than 90% of NOx. Team plans to keep monitoring Colossus 2 and other data centres.
7. Why it matters: AI demand is driving up to about 150 gigawatts of on-site gas turbine capacity in the US in coming years; satellites can watch sites that have no ground monitors.
Limit: one site; US-only satellite coverage; NOx estimate is a two-week average from coarse pixels, with stated uncertainty (870 +/- 165 kg/h); turbines are temporary and being replaced. Note: the arXiv version places the power plant at Southaven, Mississippi, just south of Memphis; MIT text says Memphis. Say "near Memphis".
India link: N (angle for ordinary viewers: TEMPO-type satellites; India's own data centre boom).
Sources: PRIMARY https://news.mit.edu/2026/data-centers-can-produce-pollution-detectable-from-space-1208 (9 Dec 2026, opened fully); paper "Quantifying AI data center nitrogen oxide (NOx) emissions from space", Proceedings of the National Academy of Sciences, DOI 10.1073/pnas.2629795123 (pnas.org page blocked to curl; abstract read on arXiv https://arxiv.org/abs/2608.22153, online 9 Dec 2026: 530 +/- 220 kg/h first detection Dec 2025; 870 +/- 165 kg/h after Feb 2026; 19 +/- 4 times the permit-based ~47 kg/h for 41 turbines). Also reported by NYT, CNET, Scientific American, Fast Company (do not name on air).
facts_as_of: 2026-12-14
MEDIA (all in /home/claude/vijay-news-server/english/pictures/):
- sci14_dcnox_1.mp4 (1920x1080, 25 fps, h264+aac silent track, 15 s): NASA SVS "TEMPO - Nitrogen Dioxide Air Pollution Over North America" (SVS 5142), hourly NO2 over North America 2 Aug 2023. Credit: NASA's Scientific Visualization Studio / Kel Elkins, Trent Schindler (USRA, GST). Licence: public domain (NASA). Label: 'File footage' (same satellite, NOT the Colossus data; date stamp 2 Aug 2023 is visible, so do not say "this shows the data centre").
- sci14_dcnox_2.jpg (1920x1080): frame from the same video at 12:25 EDT. Same credit/licence. 'File photo'.
- sci14_dcnox_3.jpg (1920x1080): frame at 15:46 EDT. Same. 'File photo'.
- sci14_dcnox_4.jpg (2438x1625): MIT News press graphic (rows of green servers, NO molecules). Credit: "MIT News; Getty Images". CC BY-NC-ND (crop only). 'Illustration'.
Strip numbers: 870 kg/h (average NOx); 19x (vs standard-controls level); 14 of 69 turbines (emission controls fitted, Jul 2026).

## 2. meridian (ROBOTICS) - Robot finds its place from satellite images, no GPS
Title: No GPS? A rover locates itself by matching what it sees to a satellite picture
Facts:
1. MIT Aerospace Controls Lab (Prof. Jonathan How; lead Mason Peterson, with Andy Li, Yixuan Jia), University of Pennsylvania (Fernando Cladera, Camillo Jose Taylor) and the US Army Research Laboratory (Carlos Nieto-Granda). MIT News 10 Dec 2026; paper in IEEE Robotics and Automation Letters.
2. The algorithm "Meridian" turns an aerial image into a map of lines (field or trail edges) and dots (trees, benches), does the same for the robot's own camera view, and matches them using how far the robot has driven and turned (drive 20 m, the match must sit 20 m further along).
3. It needs no training on the area and works in unstructured terrain (a park, a wilderness camp, forests near Boston), not only city streets with roads and buildings.
4. Tested on a four-wheeled, briefcase-sized rover using public satellite images and drone images: it located itself to within about 2 metres in every environment, even when the satellite image showed another season (green treetops versus bare trees).
5. Uses: robots in places where GPS is blocked or unreliable, and Moon/Mars, where years of orbital imagery already exist ("meter-level precision" on Mars is the researchers' hope, not tested).
Limit: field tests on one rover around Boston; 2 m accuracy; Mars/Moon use is a plan. Funding includes US Army Research Lab and Singapore DSTA: describe only as navigation research.
India link: N
Sources: PRIMARY https://news.mit.edu/2026/no-gps-no-problem-1210 (10 Dec 2026, opened fully); paper "Meridian: Metric-Semantic Primitive Matching for Cross-View Geo-Localization Beyond Urban Environments", arXiv https://arxiv.org/abs/2606.06312 (v1 4 Jun 2026; abstract page opened; arXiv licence is non-exclusive so its figures are NOT used).
facts_as_of: 2026-12-14
MEDIA:
- sci14_meridian_1.jpg (3000x2000): split photo, left tablet showing the Meridian aerial map plus camera view, right Mason Peterson and Andy Li crouched by the rover. Credit "Jennifer Chu, MIT". CC BY-NC-ND. EXACT.
- sci14_meridian_2.jpg (1500x2000): left half crop of the same photo (tablet with aerial map and ground view). Same credit. EXACT (crop only).
- sci14_meridian_3.jpg (1500x2000): right half crop (two researchers with the rover). Same credit. EXACT (crop only).
- VIDEO: MIT page embeds a YouTube clip (https://www.youtube.com/watch?v=phVyQYyAzfQ, MIT channel; the page also carries id fHjxCZ3rgqE). No mp4 on the MIT server and youtube/yt-dlp is not available here: NOT downloaded. Photos 2 and 3 are the same source image, so for variety the caller may add a NASA/JPL rover file photo (Commons "CADRE Mini Rover Drives Over a Rock (PIA25667).jpg", NASA/JPL-Caltech, public domain, https://commons.wikimedia.org/wiki/File:CADRE_Mini_Rover_Drives_Over_a_Rock_(PIA25667).jpg), which I could not download (HTTP 429).
Strip numbers: about 2 m (location error); 0 GPS; 3 kinds of terrain tested (park, wilderness camp, forest).

## 3. iceberg (AI / chemistry tools) - AI that guesses an unknown molecule from its broken pieces
Title: A physics-aware AI model identifies unknown molecules, top-10 accuracy up to 92 percent
Facts:
1. MIT (Prof. Connor Coley, lead author Runzhong Wang, with Desiree Plata, Clary Clish of the Broad Institute) with Northeastern University, ETH Zurich and UC Riverside. MIT News and journal paper both 9 Dec 2026, in Nature Methods.
2. Problem: tandem mass spectrometry smashes an unknown molecule into pieces and weighs them; most molecules are not in reference libraries, so software must predict the pieces a candidate structure would give. MIT compares it with smashing a ceramic figure and guessing the figure from what is left.
3. The model "ICEBERG 2.0" builds in physical knowledge of how molecules break (it records the collision energy, pays more attention to small fragments) and is trained to tell look-alike structures apart.
4. It raised first-attempt accuracy at naming the right structure by 15 percent over the earlier version, beat a state-of-the-art commercial method, and put the true molecule in its top 10 guesses up to 92 percent of the time.
5. Case studies: biomarkers linked to depression and to tuberculous meningitis; an unknown product forming as a pesticide breaks down in water; reaction products from mixed chemical reactions; and compounds that give the plant Ashwagandha its medicinal properties.
6. A companion model, GLACIER (NeurIPS 2026), is eight times faster.
7. Next: add a confidence score; link with a mass spectrometer in end-to-end systems for environmental monitoring and drug discovery.
Limit: lab-data tests; it ranks candidates, a scientist still confirms; confidence estimator not yet built.
India link: partial (Ashwagandha compounds in a case study; no Indian institution).
Sources: PRIMARY https://news.mit.edu/2026/better-way-to-identify-unknown-molecules-1209 (9 Dec 2026, opened fully); PAPER https://www.nature.com/articles/s41592-026-03376-4 "Neural spectral prediction for structure annotation with tandem mass spectrometry", Nature Methods, online 9 Dec 2026, open access CC BY 4.0 (page opened, abstract/figures read). Companion GLACIER arXiv https://arxiv.org/abs/2606.29161 (listed 5 Oct 2026). Two primary sources (institution release plus journal paper); no independent outlet checked.
facts_as_of: 2026-12-14
MEDIA:
- sci14_iceberg_1.png (2166x520): crop of Fig. 1b of the Nature Methods paper (input molecule to fragmentation graph to simulated mass spectrum), has small text. Credit: Wang et al., Nature Methods 2026 (https://doi.org/10.1038/s41592-026-03376-4), CC BY 4.0. 'Illustration' (data figure; crop only).
- sci14_iceberg_2.png (2169x520): crop of Fig. 4a-c of the same paper (pooled reaction experiments and ICEBERG). Same credit/licence. 'Illustration'.
- sci14_iceberg_3.jpg (2168x1445): MIT News press graphic (glowing iceberg over molecules). Credit "MIT News; Getty Images", CC BY-NC-ND (crop only). 'Illustration'.
Strip numbers: 92% (true molecule in top 10); 15% (better first-guess accuracy vs previous version); 8x (faster, GLACIER).

# CONDITIONAL (verified, but under 2 usable real pictures; use only if the caller can fetch more)

## 4. qpa (TECH / quantum) - MIT "purifies" noisy qubits
- Facts (MIT page opened fully, 9 Dec 2026): MIT physicists (Zhaoyi Li, Takuya Isogawa, Caio Silva, Isaac Chuang) with Honghao Fu (Concordia); PRX Quantum. "Quantum purity amplification" prepares several noisy copies of the same quantum state and keeps only what they share, like overlaying blurry photos; no detailed knowledge of the noise or state needed. Tested on IBM's 156-qubit Marrakesh and Boston superconducting processors, via the cloud (IBM donated credits): up to 5 copies of a two-qubit state, fidelity up by up to about 10 percentage points. Concept dates from the 1990s; next test: neutral atoms and trapped ions. Limit: small and preliminary; a complement to error correction, not a replacement.
- Sources: https://news.mit.edu/2026/new-protocol-purifies-qubits-to-preserve-their-fragile-states-1209 ; arXiv https://arxiv.org/abs/2409.18167 (authors match the release; v1 26 Sep 2024, listed revised 10 Dec 2026).
- Media: only sci14_qpa_1.jpg (3002x2002) = MIT press graphic of qubit chips, "MIT News; Melanie Gonick, MIT; Getty Images", 'Illustration'. Open-licence IBM quantum hardware photos exist on Commons (OJB Quantum, CC BY 4.0, https://commons.wikimedia.org/wiki/File:IBM_Quantum_System_One.jpg; IBM Research, CC BY 2.0, https://commons.wikimedia.org/wiki/File:IBM_Q_system_(Fraunhofer_2).jpg; label 'File photo') but Wikimedia returned HTTP 429. Retry later and it becomes a 3-picture item.
- Strip numbers: 156 qubits; 5 copies; up to 10 points higher fidelity.

## 5. lisulfur (ENERGY) - Stanford/SLAC solid-state lithium-sulfur battery stores 25% more energy
- Facts (Stanford Report 1 Dec 2026, read via fetch tool; paper opened): Stanford and SLAC (Yukio Cho lead, Jagjit Nanda senior, Stacey Bent, Hongchang Hao, 19 researchers incl. Hanyang Univ., NAU, Los Alamos, Penn). Two processing changes: partly lithiating the sulfur-electrolyte contact (ball-milling) and storing sulfur in vacuum 48 h to strip the oxide skin. About 90% of the sulfur now takes part in charging (paper: sulfur utilisation above 90%, areal capacity near 15 mAh/cm2 at 15-25 MPa pressure); about 25% more usable energy than the best reported by other groups for similar cells; projected pouch-cell energy over 500 Wh/kg (vs about 400 best prior solid-state Li-S, about 300 current Li-ion); at a 1C rate (1-hour charge) it keeps 82.1% capacity after 500 cycles. Limit: 500 Wh/kg is a projection; commercial use needs about 2,000 cycles; lithium filaments causing short circuits are unsolved; provisional patent filed.
- Sources: https://news.stanford.edu/stories/2026/12/cheaper-lighter-ev-batteries (1 Dec 2026); Nature Materials https://www.nature.com/articles/s41563-026-02813-1 (online 20 Nov 2026, open access; I could not read the exact CC licence line; Nature OA is normally CC BY 4.0, confirm before use); electrive 11 Dec 2026 report.
- Media: sci14_lisulfur_1.png (2168x660), crop of Fig. 1a (cell stack, cathode microstructure, interparticle contacts), credit Cho et al., Nature Materials 2026 (open access), 'Illustration'. The two Stanford photos are BLOCKED (HTTP 403): https://news.stanford.edu/__data/assets/image/0038/196697/lithiumsulfur-lab-shot.jpg (Yukio Cho with Stacey Bent and Jagjit Nanda holding the battery; credit Erik Zarazua) and .../0039/196698/lithiumsulfur-spectroscopy-crop.jpg (colourised microscope image of sulfur, electrolyte, carbon; credit Cube3D). If someone can fetch them it becomes a strong 3-picture item.
- Strip numbers: 25% more usable energy; 90% sulfur used; 500 Wh/kg projected.

# DROPPED (reason)
- algopilot (MIT LLM strategy picker): only a Getty illustration; no real picture.
- theseus (Network of Theseus), MIT quantum error correction 1 Dec ("New study improves error correction in quantum systems"), cantilever squeeze: Getty illustrations only.
- Rochester molybdenum + diamond tip: release is 9 Nov 2026 (ScienceDaily repost 11 Dec) = stale; also materials not tech.
- EPFL fusion L-H theory: EPFL release 20 Nov 2026 (ScienceDaily repost 5 Dec) = stale.
- Oxford bismuth sulfide solar: paper online 28 Oct 2026 (Nature, open access, CC BY 4.0), news 2 Dec; Oxford site blocked (Cloudflare), release date unverifiable, only one schematic figure; dropped.
- RPI "HARMONIC" LLM-robot control: one trade-press article, no paper, no numbers.
- EPFL MatInvent, Caltech world models: as in the 11 Dec file (illustration only / single source).
- India item: none found. Checked IISc press page, IIT Bombay/Kanpur news pages (no dated Dec items), Research Matters (latest tech-relevant items are older: IISc nanodiamond-microbot quantum sensor was 25 Mar 2026), web searches. India's "1000 km quantum-secured communication" statement (ETV Bharat, 5 Dec) is a minister's claim = excluded.
- Wikimedia Commons: all downloads HTTP 429 all session; file pages were readable and licence-checked (listed above).
- No official mp4 on any MIT page used (all MIT videos are YouTube embeds).

# Files added (only these)
/home/claude/vijay-news-server/english/pictures/sci14_dcnox_1.mp4, sci14_dcnox_2.jpg, sci14_dcnox_3.jpg, sci14_dcnox_4.jpg, sci14_meridian_1.jpg, sci14_meridian_2.jpg, sci14_meridian_3.jpg, sci14_iceberg_1.png, sci14_iceberg_2.png, sci14_iceberg_3.jpg, sci14_qpa_1.jpg (conditional), sci14_lisulfur_1.png (conditional)
