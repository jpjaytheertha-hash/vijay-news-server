"""VNN Special 5 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: India's food safety crackdown – what is on your plate. The Food Safety and Standards Authority of India (FSSAI) and
the state food safety departments have begun to name brands, order recalls and sanction prosecutions in public: one batch
of India Gate Pure Basmati Rice recalled over the fungicide isoprothiolane (14 Dec 2026), DMart's Premia rice flour
declared unsafe over chlorpyrifos, Jayshree mustard oil recalled; Bisleri prosecution sanctioned over a Goa sample (bromate
12 vs 10 micrograms a litre; PAHs flagged by the referral lab; Bisleri disputes it) and a confidential directive to all
states to step up packaged-water checks; the festive drive of 1 Sep–5 Nov 2026 (56,431 establishments inspected, 3,279.57 t
worth Rs 81.80 cr seized, 1,133 licences suspended, 410 prosecutions); Maharashtra FDA's Rs 108.45 cr supplements seizure
(Herbalife Rs 96.91 cr, lab reports awaited); national data from the Lok Sabha (2025-26: 2,23,808 samples analysed, 40,023
non-conforming, milk and dairy 37.3%, 1,918 convictions); the law (FSS Act 2006 s.59, recall regulations 2017) and what a
citizen can do (batch number, Food Safety Connect app, label reading, home tests). Facts as of 22 Dec 2026.

Slot 5 replaces Special 5 'New labour codes' (made 2 Dec 2026, off air since ~10 Dec, never uploaded – the 14 Dec
fresh-news decision retired Specials 2–8). Slot 2 (SpiceJet, made 14 Dec) is also off air now but is NOT on YouTube yet
(UPLOAD NEEDED 2) – replacing it would overwrite its rendered file before it is uploaded, so the next off-air slot was used.

Trend signal (22 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): FSSAI / food safety ≈ 12M+ in a week –
DD News Decode 'India Gate का कौन सा बासमती चावल असुरक्षित?' 2.88M/3 d (outlet, not used) and 'Decode: … Basmati … Chemical?'
904K/3 d; Tamil Thuli 'இந்தியா கேட் பாஸ்மதி அரிசிக்கு FSSAI உத்தரவு!' 2.06M/6 d; Telangana Muchata 'D-Mart Rice UNSAFE?' 1.50M/6 d;
Mathrubhumi 1.47M/7 d + 543K/7 d; Naan 2.0 1.40M/7 d; Satvik Pandey 'Herbalife ₹96 Cr Seized' 1.72M/5 d; GRUNews DMart 651K;
News Pinch 498K; SunBurn 416K; Thanthi 268K. X: 'The FSSAI has found a sample of India Gate Basmati rice to be unsafe' 455.7K
views. Bigger this week but not chosen: India-EU FTA (Special 4) and India-US deal (Special 3), Avengers Doomsday (film),
IND v SL (sport), Meloni-Modi handshake clips (outlet clips), Iran-Kuwait strikes (bulletin story, no official Indian voice).

Voices (owners' own uploads on X, contact sheets looked at, speech transcribed with faster-whisper). Downloaded from
video.twimg.com (HLS), trimmed, re-encoded under 3.8 MB and re-hosted in english/features/films/ (fs_*.mp4):
 - Sansad TV (X) 22 Oct 2026, 'Sarokar' on food safety: Pawan Agarwal, former CEO of FSSAI (132.0-178.4 s, English): "I don't
   think the citizens and consumers should be worried that all of a sudden something has gone wrong … India's food safety
   system is becoming more and more robust, more and more targeted … more officials on the ground … better laboratories …
   FSSAI has directed the state governments to ramp up enforcement drives". Sansad TV's own name strap is burnt in, so no VNN
   strap is added on top of it.
 - J P Nadda (X) 26 Sep 2025, Global Food Regulators Summit (0-35 s, English): FSSAI a global leader through Codex; hosts the
   Codex Committee on Spices and Culinary Herbs; 14 global standards. Name strap.
 - J P Nadda (X) 7 Jun 2025, World Food Safety Day (37-69.3 s, English): "… collective responsibility of the government, the
   industry, the academia and every individual to ensure that we eat right." Name strap.
 - FSSAI (X) 13 Dec 2026: TG SAFE enforcement drive in Hyderabad (0-70 s, music, on-screen text; no strap).
 - FSSAI (X) 28 Nov 2026: Kerala Food Safety Department packaged drinking water sampling (0-46 s, music; no strap).
 - FSSAI (X) 28 Nov 2026: home test for kernel-blunt adulteration in rice (0-33 s; no strap).
No agency/outlet clip used (DD News, ANI, PTI, Mathrubhumi clips are banned). Health Ministry clips of 26 Nov 2026 (Health
Secretary) were about drug regulation – not used. No speaking clip of the FSSAI CEO or the Maharashtra FDA commissioner
exists from the owners; Tukaram Mundhe's own X post is used as a quote card. Photos: FSSAI (X) enforcement drives in Kerala,
Rajasthan, Bihar, West Bengal, Telangana, Chhattisgarh and its drive infographics; no product/brand photos."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
FS = "FSSAI (X) • File photo"
MEDIA = {
    # --- films (owners' own X videos, trimmed, re-hosted unchanged) ---
    "f_tg": {"image": FILMS.format("fs_tgsafe.mp4"), "credit": "FSSAI (X) • File video • TG SAFE, Hyderabad"},
    "f_water": {"image": FILMS.format("fs_water.mp4"), "credit": "FSSAI (X) • File video • Kerala Food Safety Department"},
    "f_rice": {"image": FILMS.format("fs_rice.mp4"), "credit": "FSSAI (X) • File video"},
    "f_sansad": {"image": FILMS.format("fs_sansad.mp4"), "credit": "Sansad TV (X) • File video • Sarokar"},
    "f_codex": {"image": FILMS.format("fs_nadda_codex.mp4"), "credit": "J P Nadda (X) • File video"},
    "f_wfsd": {"image": FILMS.format("fs_nadda_wfsd.mp4"), "credit": "J P Nadda (X) • File video"},
    # --- FSSAI (X): state enforcement drives and the national drive ---
    "wb_bottle": {"image": X.format("HYRDIb5bkAAB2uc"), "credit": FS + " • West Bengal"},
    "wb_crates": {"image": X.format("HYRDIbxbkAAZh2L"), "credit": FS + " • West Bengal"},
    "wb_form": {"image": X.format("HYRDIb-bkAAzQ_n"), "credit": FS + " • West Bengal"},
    "wb_seal": {"image": X.format("HYRDIcJbkAAXjBC"), "credit": FS + " • West Bengal"},
    "tg_fish": {"image": X.format("HYJieH9bUAAD6BM"), "credit": FS + " • Telangana"},
    "tg_team": {"image": X.format("HYJieIJaYAAvsYD"), "credit": FS + " • Telangana"},
    "tg_check": {"image": X.format("HYJieH5asAALKSj"), "credit": FS + " • Telangana"},
    "d_title": {"image": X.format("HWiEG9RbsAEsiOA"), "credit": FS},
    "d_insp": {"image": X.format("HWiEG9Ga0AAdItH"), "credit": FS},
    "d_seized": {"image": X.format("HWiEG-vbIAANMwL"), "credit": FS},
    "d_items": {"image": X.format("HWiEG9Za0AA9Zpx"), "credit": FS},
    "label": {"image": X.format("HXNFvC4asAAEAzg"), "credit": FS},
    "codex": {"image": X.format("HXq0ggGbkAASmNl"), "credit": FS},
    "cg_bakery": {"image": X.format("HWbfCOebQAAc8zz"), "credit": FS + " • Chhattisgarh"},
    "cg_bakery2": {"image": X.format("HWbfCOcboAAUsVF"), "credit": FS + " • Chhattisgarh"},
    "kl_gym": {"image": X.format("HZ_MxIhagAEU5UB"), "credit": FS + " • Kerala"},
    "kl_gym2": {"image": X.format("HZ_MxIybUAAbYUN"), "credit": FS + " • Kerala"},
    "kl_gym3": {"image": X.format("HZ_MxIbbsAE4wk8"), "credit": FS + " • Kerala"},
    "rj_shop": {"image": X.format("HZoHUe7b0AEuuaM"), "credit": FS + " • Rajasthan"},
    "rj_dump": {"image": X.format("HZoHUe4bcAAfGKp"), "credit": FS + " • Rajasthan"},
    "bh_paneer": {"image": X.format("HYeF4xfbEAEpDSn"), "credit": FS + " • Bihar"},
    "bh_vats": {"image": X.format("HYeF4xMbUAA9bzH"), "credit": FS + " • Bihar"},
    "bh_street": {"image": X.format("HYeF4xHboAAOSh6"), "credit": FS + " • Bihar"},
}

def FX(**k): return {"fx": k}

S_RICE = ("IANS 14 Dec 2026 (FSSAI directed KRBL Ltd to recall a batch of India Gate Pure Basmati Rice; Isoprothiolane above the "
          "prescribed limit; re-analysed on appeal; prosecution sanctioned) ; Telangana Today 14 Dec 2026 ; Gujarat Samachar 16 Dec 2026 "
          "(sample collected from premises of Avenue Supermarts, which runs DMart) ; South Matters (recall covers only the tested batch; "
          "prosecution cleared against KRBL's Delhi and Punjab units; Align Retail challenged the analyst's report, sample expired before "
          "retest; KRBL and Align did not immediately respond) ; Upstox 14 Dec 2026 (Premia rice flour, chlorpyriphos, Align Retail Trades "
          "a wholly owned DMart subsidiary) ; Free Press Journal 15 Dec 2026 ; ThePrint/PTI 14 Dec 2026 (Jayshree mustard oil recall and "
          "prosecution; Morella Farmpro oregano) ; "
          "https://ianslive.in/fssai-orders-recall-of-india-gate-basmati-rice-batch-over-fungicide-residue--20261214145430 ; "
          "https://telanganatoday.com/fssai-orders-recall-of-india-gate-basmati-rice-batch-over-unsafe-fungicide-levels ; "
          "https://english.gujaratsamachar.com/news/national/fssai-orders-recall-of-india-gate-basmati-rice-batch-over-excess-fungicide-residues-20407220253 ; "
          "https://www.southmatters.com/national/india-gate-rice-recall-fssai-dmart-rice-flour-2026/ ; "
          "https://upstox.com/news/market-news/stocks/d-mart-shares-drop-1-as-fssai-declares-premia-rice-flour-sample-unsafe-all-you-need-to-know/article-204996/ ; "
          "https://www.freepressjournal.in/india/fssai-flags-dmart-rice-flour-jayshree-mustard-oil-tru-flavr-oregano-over-excess-pesticide-residues ; "
          "https://theprint.in/economy/fssai-orders-prosecution-against-jayshree-industries-finds-mustard-oil-sample-unsafe/3126399/")
S_WATER = ("Business Standard 23 Nov 2026 (Bisleri prosecution sanctioned, Goa sample, bromate above limit, referral lab detected PAHs; "
           "Bisleri says independent tests showed bromate within limits) ; Deccan Chronicle (sixth sample 12 micrograms per litre vs limit "
           "10) ; Oneindia 23 Nov 2026 (six samples collected 30 Sep 2025; 143 plants) ; Siasat/PTI 30 Nov 2026 (criminal case filed in a "
           "Goa court; second case, Jalpaiguri, coliform) ; Business Standard 28 Nov 2026 (Bisleri says it had already recalled the West "
           "Bengal batch, seeks review) ; Reuters via BusinessWorld 26 Nov 2026 (confidential directive to all states: regular inspections "
           "and risk-based sampling of packaged drinking water; $3.5 bn market) ; FSSAI (X) 28 Nov 2026 (Kerala packaged water sampling "
           "video; FSSAI and state departments collecting samples across the country) ; "
           "https://www.business-standard.com/industry/news/from-bisleri-to-pepsico-fssai-steps-up-action-against-food-companies-126112300366_1.html ; "
           "https://www.deccanchronicle.com/amp/nation/current-affairs/bisleri-says-products-safe-amid-fssai-prosecution-over-water-sample-2007033 ; "
           "https://www.oneindia.com/india/bisleri-says-its-water-is-safe-disputes-fssai-findings-over-goa-plant-sample-8267389.html ; "
           "https://www.siasat.com/case-against-bisleris-goa-over-failed-samples-of-drinking-water-3590575/ ; "
           "https://bworldonline.com/world/2026/11/26/797025/india-orders-tougher-surveillance-of-packaged-water-scrutiny-set-to-cover-pepsico-and-coca-cola/ ; "
           "https://x.com/fssaiindia/status/2126704478355443992")
S_DRIVE = ("FSSAI (X) 7 Nov 2026 drive infographics (56,431 establishments inspected; 3,279.57 MT worth Rs 81.80 cr seized; oils, milk, "
           "paneer, sweets, khoya, ghee, bakery, namkeen) ; Outlook 8 Nov 2026 ; Asianet Newsable 8 Nov 2026 (10,047 improvement "
           "notices; 43,939 samples, 23,648 analysed, 2,273 non-compliant) ; NationPath (1,133 suspended, 52 cancelled, 314 sealed, 410 "
           "prosecutions) ; FSSAI (X) 13 Dec 2026 TG SAFE video (11 units in Hyderabad; 19,937 kg worth Rs 24.59 lakh and 225 kg of "
           "titanium dioxide seized; 6 licences suspended) ; "
           "https://www.outlookindia.com/national/fssai-seizes-food-worth-818-crore-suspends-1100-licences-in-two-months ; "
           "https://newsable.asianetnews.com/business/fssai-seizes-3279-tonnes-of-food-products-in-nationwide-crackdown-drive-articleshow-h3ywmvx ; "
           "https://www.nationpathindia.com/health/fssai-seizes-food-products-worth-81-crore-nationwide-drive-2026-1 ; "
           "https://x.com/fssaiindia/status/2132115760067826168")
S_SUPP = ("ETV Bharat 3 Dec 2026 (Maharashtra FDA seized supplements worth Rs 108.45 cr; Herbalife Rs 96.91 cr from 12 warehouses; "
          "Commissioner Tukaram Mundhe) ; AIR News / airnews.in 4 Dec 2026 (drive on 27-28 Nov across seven divisions; legal proceedings "
          "after lab reports) ; The Hindu via Khanlist (177 food safety officers, 242 establishments, 719 samples sent to five labs) ; "
          "Tukaram Mundhe (X) 4 Dec 2026 ('Public trust is not for sale') ; Business Standard 23 Nov 2026 (notices to Nestle India on "
          "Lactogen Pro 1 and Nan Excella Pro claims, to Zydus Wellness on Complan; energy-drink label action on PepsiCo's Sting, Red "
          "Bull; companies challenged earlier directions in court) ; FSSAI (X) 20 Dec 2026 (Kerala: 237 gyms and fitness centres "
          "inspected) ; https://www.etvbharat.com/en/state/maharashtra-fda-seizes-supplements-protein-powders-worth-rs-108-cr-for-mislabelling-quality-issues-enn26120306940 ; "
          "https://www.airnews.in/articles/c27fbb1beb-maharashtra-fda-seizes-108-45-crore-supplements-flags-herbalife-stock ; "
          "https://khanlist.com/story/maharashtra-fda-seizes-supplements-worth-10845-crore-6c744348 ; "
          "https://x.com/Tukaram_IndIAS/status/2128880938138685744 ; https://x.com/fssaiindia/status/2134649900457668972 ; "
          "https://www.business-standard.com/industry/news/from-bisleri-to-pepsico-fssai-steps-up-action-against-food-companies-126112300366_1.html")
S_DATA = ("Lok Sabha Unstarred Question 1093, 24 Jul 2026, MoS Health Prataprao Jadhav (2,23,808 samples analysed in 2025-26; 40,023 "
          "non-conforming; 31,878 civil cases with penalty; 1,918 convictions; data provisional; #HarLabelKuchKahtaHai) ; ANI via Tribune "
          "24 and 31 Jul 2026 (5,20,566 inspections in 2025-26 vs 4,01,391 in 2024-25) ; Asianet Newsable ; Rural Voice (milk and dairy: "
          "14,668 of 39,351 non-conforming, 37.3%, Lok Sabha reply) ; ThePrint (conviction rate about 2% in 2021-22 to 4.8% in 2025-26) ; "
          "Sansad TV (X) 22 Oct 2026 Sarokar, Pawan Agarwal, former CEO FSSAI ; "
          "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU1093_HciY1m.pdf ; "
          "https://www.tribuneindia.com/news/over-40000-food-samples-failed-safety-tests-in-fy26-govt-tells-parliament/ ; "
          "https://newsable.asianetnews.com/business/one-in-five-food-samples-failed-safety-tests-in-india-in-2025-26-articleshow-ibipeo0 ; "
          "https://eng.ruralvoice.in/milk-quality-concerns-deepen-37-pc-of-samples-fail-fssai-standards-in-fy26-over-11700-cases-filed ; "
          "https://theprint.in/health/only-3-of-food-safety-violations-over-last-5-years-ended-in-convictions-parliament-data-shows/3002070/ ; "
          "https://x.com/sansad_tv/status/2113189868331295022")
S_LAW = ("Food Safety and Standards Act 2006, section 59 (unsafe food: no injury up to three months and Rs 3 lakh; death not less than "
         "seven years extendable to life and fine not less than Rs 10 lakh) – Indian Kanoon, Assam FDA legal note, Legal Service India ; "
         "USDA FAS GAIN report on the Food Safety and Standards (Food Recall Procedure) Regulations 2017 ; South Matters (sanction for "
         "prosecution is not a conviction) ; Outlook Business (Goa case: maximum Rs 3 lakh and three months sought) ; J P Nadda (X) 26 Sep "
         "2025 (FSSAI hosts the Codex Committee on Spices and Culinary Herbs; 14 global standards) ; FSSAI (X) Codex delegation ; "
         "https://future.indiankanoon.org/doc/770337/ ; "
         "https://fda.assam.gov.in/sites/default/files/swf_utility_folder/departments/cfs_lipl_in_oid_10/menu/document/Legal%20implication%20of%20FSS%20Act%2C%202006.pdf ; "
         "https://www.legalserviceindia.com/Legal-Articles/safeguarding-the-plate-an-in-depth-examination-of-the-food-safety-and-standards-act-2006-in-india/ ; "
         "https://www.fas.usda.gov/data/india-fssai-publishes-final-regulations-food-recall-procedures ; "
         "https://www.outlookbusiness.com/news/fssai-files-case-against-bisleris-goa-official-over-alleged-failed-samples-of-drinking-water ; "
         "https://x.com/JPNadda/status/1971486834556535138")
S_YOU = ("FSSAI (X) 22 Dec 2026 (Food Safety Connect App: report a food safety issue, track the complaint, verify a licence) ; FSSAI (X) "
         "label-reading campaign #HarLabelKuchKehtaHai ; FSSAI (X) 19 Dec 2026 coconut-oil home test and 28 Nov 2026 rice kernel-blunt "
         "test (#NoToAdulteration) ; South Matters (keep the pack, note the batch number, check with the store or company) ; J P Nadda (X) "
         "7 Jun 2025 World Food Safety Day ; https://x.com/fssaiindia/status/2135209437510136049 ; "
         "https://x.com/fssaiindia/status/2126498962882670987 ; https://x.com/fssaiindia/status/2127588755473404085 ; "
         "https://x.com/JPNadda/status/1931307054309814423 ; https://www.southmatters.com/national/india-gate-rice-recall-fssai-dmart-rice-flour-2026/")

CH = [
 ch("INDIA", "New Delhi", "The rice that failed twice", "Act one. The rice that failed twice.",
    "1 BATCH", "recalled", ["Sample from a supermarket", "Failed two labs", "Prosecution sanctioned"], S_RICE, [
   ("Picture a supermarket shelf, and on it, a bag of basmati from one of the country's best-known rice brands.", "wb_seal"),
   ("Food safety officers picked one pack off that shelf, sealed it and sent it to a government laboratory.", "wb_form"),
   ("The lab found a fungicide called isoprothiolane, which farmers spray on paddy, above the limit the law allows.", FX(type="title", kicker="The finding", text="Fungicide above the limit")),
   ("The company appealed, so the sample went to a second, referral laboratory.", FX(type="timeline", title="How a sample is judged", items=[["Shelf", "sample picked"], ["Lab 1", "fails"], ["Appeal", "re-test"], ["Lab 2", "unsafe"]], active=3)),
   ("The second lab agreed: unsafe.", FX(type="title", kicker="Referral laboratory", text="Declared unsafe")),
   ("The Food Safety and Standards Authority of India then ordered KRBL, the maker of India Gate, to recall that batch from the market at once.", FX(type="number", value=1, label="batch of India Gate Pure Basmati recalled", sub="FSSAI order • only the tested batch, not every pack", kicker="Recall")),
   ("It also granted sanction to prosecute the company's units in Delhi and Punjab.", FX(type="title", kicker="Next step", text="Sanction to prosecute")),
   ("The same week, the regulator declared a sample of DMart's own Premia rice flour unsafe, over a pesticide called chlorpyrifos.", FX(type="title", kicker="Same week", text="Rice flour • Pesticide")),
   ("The retailer's arm had challenged the first report, but the sample expired before it could be tested again, and the authority still held it unsafe.", "wb_crates"),
   ("A batch of Jayshree mustard oil was ordered off shelves too, and a brand of oregano was flagged for pesticide residues.", FX(type="title", kicker="Also flagged", text="Mustard oil • Oregano")),
   ("Neither rice company had commented when the orders were made public, and sanction to prosecute is not a conviction: the courts will decide.", FX(type="title", kicker="Fair to say", text="Sanction is not a conviction")),
   ("What is new is not the testing, but the naming.", FX(type="title", kicker="What is new", text="Brands named in public")),
   ("And the biggest name had already come out a few weeks earlier, on a bottle of water.", ("f_water", 2)),
 ]),
 ch("INDIA", "Goa and Jalpaiguri", "The bottle everyone trusts", "Act two. The bottle everyone trusts.",
    "12 vs 10", "bromate, micrograms a litre", ["Goa sample", "Bisleri disputes it", "Every brand to be checked"], S_WATER, [
   ("For millions of Indian families, packaged water is the safe choice when the tap is not.", "wb_bottle"),
   ("So when the regulator announced that a sample of Bisleri, the country's biggest water brand, was unsafe, people paid attention.", FX(type="title", kicker="The biggest name", text="Packaged water sample unsafe")),
   ("Officials had picked six samples from its plant in Goa.", FX(type="number", value=6, label="samples taken at the Goa plant", sub="one failed the bromate test", kicker="Goa")),
   ("One showed bromate, a by-product of disinfecting water, at twelve micrograms a litre, against a limit of ten.", FX(type="versus", title="Bromate (micrograms a litre)", left=["10", "LEGAL LIMIT"], right=["12", "ONE GOA SAMPLE"], note="Food safety laboratory report")),
   ("On appeal, the referral lab found bromate within the limit, but flagged other compounds called polynuclear aromatic hydrocarbons.", FX(type="title", kicker="Referral lab", text="New compounds flagged")),
   ("The authority sanctioned prosecution, and a criminal case followed in a court in Goa.", "wb_form"),
   ("A second sample, from a plant in Jalpaiguri in West Bengal, failed over coliform bacteria.", FX(type="title", kicker="Second case", text="Jalpaiguri • Coliform")),
   ("Bisleri says its water is safe, that independent tests put bromate within limits, and that it had already recalled the West Bengal batch.", FX(type="quote", text="Bisleri is safe for consumption.", name="Bisleri International", role="Company statement")),
   ("It runs one hundred and forty-three plants, and says it will keep cooperating with the regulator.", FX(type="number", value=143, label="plants in Bisleri's network", sub="company statement", kicker="Scale")),
   ("The regulator's answer was to widen the net.", FX(type="title", kicker="The response", text="Check every brand")),
   ("In a confidential letter, it told every state to run regular inspections and risk-based sampling of all packaged water.", "wb_crates"),
   ("That covers a market worth about three and a half billion dollars, and every big brand in it.", FX(type="number", value=3.5, dec=1, prefix="$", suffix=" BN", label="India's packaged water market", sub="all brands under watch", kicker="Market")),
   ("Here is what that looks like on the ground in Kerala.", ("f_water", 3)),
 ]),
 film("Kerala", "Testing the water", "Kerala's food safety officers sample packaged water.", "f_water", 0, 46,
      "In this official video, Kerala's food safety officers collect samples of many packaged drinking water brands for testing, as FSSAI and state departments sample water across the country.",
      S_WATER, tag="OFFICIAL FILM"),
 ch("INDIA", "Across India", "Fifty-six thousand doors", "Act three. Fifty-six thousand doors.",
    "56,431", "places inspected", ["Festive season drive", "3,279 tonnes seized", "1,133 licences suspended"], S_DRIVE, [
   ("The water case was part of something much bigger.", "d_title"),
   ("Ahead of the festive season, food safety teams in every state knocked on door after door for more than two months.", FX(type="timeline", title="The festive drive", items=[["1 Sep", "Drive begins"], ["Festivals", "Sweets, ghee, oil"], ["5 Nov", "Drive ends"]], active=2)),
   ("They inspected fifty-six thousand four hundred and thirty-one shops, kitchens and factories.", FX(type="number", value=56431, label="food establishments inspected", sub="1 September to 5 November", kicker="The drive")),
   ("They seized more than three thousand two hundred tonnes of food.", FX(type="number", value=3279, suffix=" T", label="of food seized", sub="banned and non-compliant products", kicker="Seized")),
   ("Its value was about eighty-two crore rupees.", FX(type="number", value=81.8, dec=1, prefix="Rs ", suffix=" CR", label="value of food seized", sub="FSSAI estimate", kicker="Worth")),
   ("Milk, paneer and oil topped the list, along with sweets, khoya, ghee, bakery items and namkeen.", "d_items"),
   ("Nearly forty-four thousand samples went to labs.", FX(type="number", value=43939, label="food samples collected", sub="23,648 analysed so far", kicker="Samples")),
   ("Of the first twenty-three thousand tested, about one in ten failed.", FX(type="ring", value=10, suffix="%", label="of tested samples non-compliant", sub="2,273 of 23,648", kicker="Results")),
   ("Eleven hundred and thirty-three licences were suspended, three hundred and fourteen premises sealed, and four hundred and ten prosecutions started.", FX(type="versus", title="Action taken", left=["1,133", "SUSPENDED"], right=["410", "PROSECUTED"], note="Plus 52 licences cancelled, 314 premises sealed")),
   ("In Bihar, officers found paneer being made in a backyard in open vats.", "bh_vats"),
   ("In Chhattisgarh, they walked into a bakery in Raipur.", "cg_bakery"),
   ("In Telangana, they checked fish markets in Hyderabad.", "tg_fish"),
   ("And in another Hyderabad drive, the state's own food safety authority filmed what it found inside spice and paste units.", ("f_tg", 4)),
 ]),
 film("Hyderabad, Telangana", "Inside a raid", "What the inspectors found in Hyderabad.", "f_tg", 0, 70,
      "In this official video, Telangana's food safety authority raids eleven units making spices, ginger-garlic paste and fried onions, finds unhygienic premises and pest infestation, seizes nearly twenty thousand kilos of food and two hundred and twenty-five kilos of titanium dioxide, and suspends six licences.",
      S_DRIVE, tag="OFFICIAL FILM"),
 ch("INDIA", "Mumbai, Maharashtra", "The supplement shelf", "Act four. The supplement shelf.",
    "Rs 108 CR", "supplements seized", ["Two-day drive", "Labels and claims", "Lab reports awaited"], S_SUPP, [
   ("Now walk into a gym, or open a shopping app, and look at the protein powder.", "kl_gym"),
   ("In just two days, Maharashtra's Food and Drug Administration sent one hundred and seventy-seven officers into gyms, warehouses and quick-commerce stores.", FX(type="number", value=177, label="food safety officers on the drive", sub="242 establishments • 7 divisions", kicker="Maharashtra")),
   ("They seized supplements and protein products worth one hundred and eight crore rupees, the biggest such seizure in the department's history.", FX(type="number", value=108.45, dec=2, prefix="Rs ", suffix=" CR", label="supplements and protein products seized", sub="suspected substandard or misbranded", kicker="Record seizure")),
   ("Nearly nine in ten rupees of that stock came from one company, Herbalife, from twelve of its warehouses.", FX(type="ring", value=89, suffix="%", label="of the seized stock: one company", sub="Rs 96.91 cr • 12 warehouses", kicker="Herbalife")),
   ("Seven hundred and nineteen samples went to five labs, and legal action will follow only after the reports come in.", FX(type="number", value=719, label="samples sent to five laboratories", sub="action after lab reports", kicker="Next")),
   ("Commissioner Tukaram Mundhe put it simply.", FX(type="quote", text="Public trust is not for sale.", name="Tukaram Mundhe", role="Commissioner, Maharashtra FDA")),
   ("When a family buys a health supplement, he wrote, it is buying on trust.", "kl_gym2"),
   ("Kerala's food safety teams carried the same checks into two hundred and thirty-seven gyms and fitness centres.", FX(type="number", value=237, label="gyms and fitness centres inspected", sub="Kerala statewide drive", kicker="Kerala")),
   ("The national regulator has also gone after claims on the label.", "label"),
   ("It asked for scientific proof behind claims on popular infant nutrition products and a well-known health drink.", FX(type="title", kicker="Claims on trial", text="Prove it, or drop it")),
   ("It has told drink makers they cannot call a product an energy drink when no such standard exists, and companies have challenged that in court.", FX(type="title", kicker="In court", text="The 'energy drink' label")),
   ("The message from every level is the same: what the label promises, the product must deliver.", "kl_gym3"),
   ("The Union Health Minister has framed it as everyone's job.", ("f_wfsd", 2)),
 ]),
 film("New Delhi", "Everyone's job", "Union Health Minister J P Nadda.", "f_wfsd", 0, 32.3,
      "In this official video, Union Health Minister J P Nadda says food safety is a collective responsibility of the government, the industry, the academia and every individual, to ensure that we eat right.",
      S_YOU, tag="IN THEIR OWN WORDS", speaker={"name": "J P Nadda", "role": "Union Health Minister • World Food Safety Day"}),
 ch("INDIA", "New Delhi", "One in five", "Act five. One in five.",
    "40,023", "samples failed", ["2.24 lakh tested", "Milk worst hit", "Convictions rising"], S_DATA, [
   ("So how safe is the food on an average Indian plate?", FX(type="title", kicker="The big question", text="How safe is your plate?")),
   ("The government's own answer to Parliament is the best guide we have.", "d_insp"),
   ("In the last financial year, labs analysed two lakh twenty-three thousand food samples.", FX(type="number", value=223808, label="food samples analysed", sub="2025-26 • provisional", kicker="Tested")),
   ("Forty thousand of them did not conform to the rules.", FX(type="number", value=40023, label="samples non-conforming", sub="unsafe, substandard or misbranded", kicker="Failed")),
   ("That is close to one in every five.", FX(type="ring", value=18, suffix="%", label="of food samples failed", sub="about one in five • 2025-26", kicker="One in five")),
   ("Not every failure is dangerous: the count includes wrong labels and low quality, not only unsafe food.", FX(type="title", kicker="Read carefully", text="Unsafe • Substandard • Misbranded")),
   ("Milk and dairy fared worst, with more than one in three samples failing.", FX(type="ring", value=37, suffix="%", label="of milk and dairy samples failed", sub="14,668 of 39,351", kicker="Milk")),
   ("Inspections rose to a record five lakh twenty thousand, up from about four lakh the year before.", FX(type="versus", title="Inspections (lakh)", left=["4.0", "2024-25"], right=["5.2", "2025-26"], note="Lok Sabha reply")),
   ("Thirty-one thousand eight hundred and seventy-eight cases ended in penalties.", FX(type="number", value=31878, label="civil cases decided with penalty", sub="2025-26", kicker="Penalties")),
   ("But only one thousand nine hundred and eighteen ended in a criminal conviction, and critics point to that gap.", FX(type="number", value=1918, label="criminal convictions", sub="2025-26 • the gap critics flag", kicker="Convictions")),
   ("The conviction rate has more than doubled in five years, from about two per cent to nearly five.", FX(type="number", value=4.8, dec=1, **{"from": 2}, suffix="%", label="conviction rate", sub="about 2% in 2021-22", kicker="Rising")),
   ("So should you panic about every meal?", "bh_street"),
   ("A former chief of the regulator answered that question on Sansad TV.", ("f_sansad", 3)),
 ]),
 film("New Delhi", "Should you be worried?", "Former FSSAI chief Pawan Agarwal on Sansad TV.", "f_sansad", 0, 46.4,
      "On Sansad TV, Pawan Agarwal, a former chief executive of FSSAI, says citizens need not fear that something has suddenly gone wrong: India's food safety system is becoming more robust and targeted, with more officials, better laboratories and more enforcement.",
      S_DATA, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "New Delhi", "The law with teeth", "Act six. The law with teeth.",
    "LIFE", "maximum sentence", ["FSS Act 2006", "Recall rules", "Global standards"], S_LAW, [
   ("Behind every recall order is one law: the Food Safety and Standards Act of two thousand and six.", FX(type="title", kicker="The law", text="Food Safety and Standards Act, 2006")),
   ("It treats unsafe food very differently from a wrong label.", "rj_shop"),
   ("Selling unsafe food that harms no one can bring up to three months in jail and a fine of three lakh rupees.", FX(type="number", value=3, prefix="Rs ", suffix=" LAKH", label="fine for unsafe food, no injury", sub="plus up to 3 months in jail • Section 59", kicker="Lowest tier")),
   ("If it causes a death, the sentence is at least seven years and can be life, with a fine of at least ten lakh.", FX(type="versus", title="Unsafe food that kills", left=["7 YRS", "MINIMUM"], right=["LIFE", "MAXIMUM"], note="Fine at least Rs 10 lakh • Section 59")),
   ("Recall rules, in force since twenty seventeen, make the company pull every pack of a failed batch and report back.", FX(type="title", kicker="Recall rules", text="Pull every pack • Report back")),
   ("Food that fails can be destroyed on the spot, as officers did in Rajasthan.", "rj_dump"),
   ("The test, the appeal and the court route protect companies too, so that one bad sample does not ruin an honest brand.", FX(type="title", kicker="Due process", text="Test • Appeal • Court")),
   ("Food from India is also judged abroad.", "codex"),
   ("India helps write global food rules at Codex, the international standards body.", FX(type="title", kicker="Codex", text="India writes global rules")),
   ("It hosts the Codex committee on spices, which has framed fourteen global standards.", FX(type="number", value=14, label="global standards from the spices committee", sub="India hosts the Codex committee", kicker="Spices")),
   ("Here is the Health Minister on that role.", ("f_codex", 3)),
 ]),
 film("New Delhi", "India at the global table", "Union Health Minister J P Nadda.", "f_codex", 0, 35,
      "In this official video, Union Health Minister J P Nadda says FSSAI has emerged as a global leader in food safety through the Codex Alimentarius Commission, hosts the Codex committee on spices and has developed fourteen global standards.",
      S_LAW, tag="IN THEIR OWN WORDS", speaker={"name": "J P Nadda", "role": "Union Health Minister"}),
 ch("INDIA", "Your kitchen", "Your kitchen, your lab", "Act seven. Your kitchen, your lab.",
    "1 APP", "to complain", ["Check the batch", "Read the label", "Report it"], S_YOU, [
   ("So what can you do, standing in your own kitchen?", FX(type="title", kicker="For you", text="Your kitchen, your lab")),
   ("First, keep the pack until the food is finished, because the batch number printed on it is your proof.", FX(type="title", kicker="Step one", text="Keep the pack • Note the batch")),
   ("If a recall is announced, check that number with the store or the company.", "wb_seal"),
   ("Second, read the label: ingredients, nutrition, the use-by date and the licence number.", "label"),
   ("The regulator's campaign has a simple name: every label says something.", FX(type="title", kicker="#HarLabelKuchKehtaHai", text="Every label says something")),
   ("Third, if something looks or smells wrong, report it on the Food Safety Connect app.", FX(type="title", kicker="Step three", text="Food Safety Connect app")),
   ("You can track your complaint there, and check whether a shop's licence is real.", "tg_team"),
   ("Fourth, learn a few home tests for milk, oil, spices and rice that the regulator publishes free.", "tg_check"),
   ("And remember the numbers: four in five samples pass, and the ones that fail are now being named.", FX(type="versus", title="Food samples, 2025-26", left=["82%", "PASSED"], right=["18%", "FAILED"], note="Lok Sabha reply")),
   ("That bag of basmati was caught because someone took it off a shelf and tested it, twice.", FX(type="title", kicker="Back to the rice", text="Caught by testing, twice")),
   ("The more samples are taken, the harder it is for unsafe food to hide.", "d_seized"),
   ("Here is one of those simple tests, for your rice.", ("f_rice", 3)),
 ]),
 film("New Delhi", "Try it at home", "The regulator's own rice test.", "f_rice", 0, 33,
      "In this official video, FSSAI shows a simple home test for kernel-blunt adulteration in rice: adulterated rice shows blackish, dull grains with a fishy smell.",
      S_YOU, tag="OFFICIAL FILM"),
]

if __name__ == "__main__":
    d = feature(5, "food_safety", "What's on your plate? India's food safety crackdown", "VNN Special",
                "A bag of basmati from one of the country's best-known rice brands was taken off a supermarket shelf, and failed a government lab test, twice. The regulator ordered that batch off the market, and it is not alone. In this VNN Special: which everyday foods failed, how the crackdown works, and what you can check in your own kitchen.",
                CH, MEDIA, youtube={
                    'title': "FSSAI Crackdown Explained: India Gate Rice Recall, Bisleri Case & Your Plate | VNN Special",
                    'hook': 'IS YOUR FOOD SAFE?', 'hook2': '1 IN 5 SAMPLES FAILED',
                    'first': "FSSAI's food safety crackdown explained: why one batch of India Gate basmati rice was recalled, the Bisleri water case, DMart rice flour, the festive drive that seized ₹81.8 crore of food, Maharashtra's ₹108 crore supplements seizure, and how to check your own food.",
                    'tags': ['FSSAI', 'India Gate rice recall', 'India Gate basmati FSSAI', 'Bisleri FSSAI', 'DMart rice flour unsafe', 'food adulteration India', 'food safety India', 'FSSAI recall', 'isoprothiolane rice', 'Herbalife Maharashtra FDA', 'Tukaram Mundhe', 'milk adulteration test', 'Food Safety Connect app', 'how to check adulteration at home', 'FSSAI explained'],
                    'hashtags': ['#FSSAI', '#FoodSafety', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'India',
                    'trend_signal': "YouTube search, this week, by views (22 Dec 2026): FSSAI / food safety ≈ 12M+ – DD News Decode India Gate 2.88M/3 d + 904K; Tamil Thuli 2.06M/6 d; Telangana Muchata D-Mart rice 1.50M/6 d; Mathrubhumi 1.47M/7 d; Naan 2.0 1.40M/7 d; Satvik Pandey Herbalife 1.72M/5 d; GRUNews 651K; News Pinch 498K; X: India Gate unsafe post 455.7K views",
                })
    d["feature"].update(made="22 Dec 2026", facts_as_of="22 Dec 2026 (India Gate batch recall 14 Dec 2026; Bisleri prosecution sanctioned 22 Nov 2026, disputed by the company; FSSAI festive drive 1 Sep-5 Nov 2026; Lok Sabha data for 2025-26, provisional)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "5_food_safety.json"), "w"), ensure_ascii=False, indent=1)
