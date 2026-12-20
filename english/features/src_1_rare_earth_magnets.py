"""VNN Special 1 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: India's first commercial-scale rare earth permanent magnet plant (Midwest Energy / Midwest Advanced Materials, IDA
Bollaram near Hyderabad, inaugurated 14 Dec 2026 by Heavy Industries and Steel Minister H D Kumaraswamy) and the national
push behind it. Arc: the magnet in your pocket (what NdFeB magnets do; India imports all, ~90% from China) -> April 2025,
when China tightened exports (seven heavy rare earths, licences; Indian carmakers warned of a halt; October 2025 curbs
paused, pause now runs to 10 Jan 2027) -> rich in sand, poor in magnets (8.52 Mt REO resources, third-largest reserves,
2,900 t produced vs China's 270,000 t; PM in Parliament and at the Red Fort) -> the plan (Cabinet 26 Nov 2025: Rs 7,280 cr
scheme, 6,000 t a year; National Critical Mineral Mission Rs 16,300 cr + Rs 18,000 cr; rare earth corridors in Budget
2026-27; ECMS first magnet unit; Rs 2,814 cr processing scheme) -> inside Bollaram (Rs 250 cr, 500 t a year, NFTDC
technology, IREL oxides to 2028, LoI for 1,200 t, 5,000 t by 2029, sales from January 2027) -> the honest maths (25-30%
dearer than Chinese magnets until scale; demand about 4,000 t a year and doubling by 2030; expert caveat on raw materials and
the midstream) -> what it means for you (EVs, phones, wind, defence; Rajasthan deposits; Kumaraswamy: global supplier).
Facts as of 20 Dec 2026.

Slot 1 replaces Special 1 'Shaurya Bhawan' (made 11 Dec 2026, off air since ~19 Dec, already on YouTube
https://youtu.be/zDCtMEx9McY) – the lowest slot whose Special is off air.

Trend signal (20 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): rare earth / India's first magnet plant
≈ 1.6M in under a week – Ranveer Allahbadia 'Can India Break China's 40-Year Rare Earth Monopoly?' 694K/4 d; Coffee With
Sumeet Jaiswal 'Secret Magnet Plant … China' 197K/1 d; 'India discovered something in its salt deposits' 198K/5 d; ANI
'Kumaraswamy's big update on India's 1st rare earth magnet plant' 116K/4 d (outlet, not used); Study Glows 91K/4 d; Angel
investments 'January 10 – China's new game' 87K/3 d; News India Malayalam 78K/5 d; Raj News Telugu 78K/5 d. X: Al Jazeera
English 'India opens rare-earth magnet facility' 51.6K views. Bigger this week but not chosen: India-EU FTA (Special 4),
India-US deal (Special 3), Avengers Doomsday (film), IND v SL ODIs (sport), UP 'CM Kamal Yojana' (state scheme before an
election), Army's TAARA humanoid robot (a start-up's display, no deployment plan; ~2M).

Voices (owners' own uploads on X, contact sheets looked at, speech transcribed with faster-whisper). The clips were
downloaded from video.twimg.com (HLS), trimmed and re-hosted unchanged in english/features/films/ because X's progressive
mp4 links could not be read from this run:
 - Ministry of Heavy Industries (X) 25 Mar 2026: PM Narendra Modi in Parliament (9.9 s, Hindi): "Big steps are also being
   taken to reduce foreign dependence in rare earth minerals."
 - PIB India (X) 15 Aug 2026: PM Modi at the Red Fort, 80th Independence Day (0-39.5 s, Hindi): technology depends on
   critical minerals; National Critical Mineral Mission; agreements with many countries; the world now trusts India here.
 - Ashwini Vaishnaw (X) 30 Mar 2026: ECMS approvals (55.5-82.5 s, English/Hindi): "the first rare earth permanent magnet
   unit is also approved today … their own technology, their own IP … a group of IIT Kanpur passouts."
 - H D Kumaraswamy (X) 19 Nov 2026: REPM review (7.5-41 s, English): Cabinet approved the scheme in November 2025 with an
   outlay of Rs 7,280 cr; "Our ambition should not stop at import substitution. India should aspire to become a credible
   global supplier of permanent magnets."
 - PIB India (X) 6 Nov 2026: critical minerals explainer (0-88 s, English, vertical): processing concentrated in a few
   global locations; the Rs 2,814 cr capex scheme for lithium and nickel processing.
No agency/outlet clip used (ANI, DD News, PTI clips of the plant opening are banned). No stock shots: official photos/videos
and VNN graphics only."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
HDK = "HD Kumaraswamy (X) • File photo"
PIB = "PIB India (X) • File photo"
MHI = "Ministry of Heavy Industries (X) • File photo"
MEDIA = {
    # --- films (owners' own X videos, trimmed, re-hosted unchanged) ---
    "pm_parl": {"image": FILMS.format("rem_pm_parliament.mp4"), "credit": "Ministry of Heavy Industries (X) • File video • Narendra Modi"},
    "pm_fort": {"image": FILMS.format("rem_pm_redfort.mp4"), "credit": "PIB India (X) • File video • Narendra Modi"},
    "av": {"image": FILMS.format("rem_vaishnaw_ecms.mp4"), "credit": "Ashwini Vaishnaw (X) • File video"},
    "hdk": {"image": FILMS.format("rem_kumaraswamy.mp4"), "credit": "HD Kumaraswamy (X) • File video"},
    "pib_proc": {"image": FILMS.format("rem_pib_processing.mp4"), "credit": "PIB India (X) • File video"},
    # --- H D Kumaraswamy (X) 15 Dec 2026: inauguration at IDA Bollaram, 14 Dec 2026 ---
    "ribbon": {"image": X.format("HZjquC3bwAARukW"), "credit": HDK},
    "lamp": {"image": X.format("HZjq6s6agAAvdtk"), "credit": HDK},
    "banner": {"image": X.format("HZjq7cTacAA_QUV"), "credit": HDK},
    "hold": {"image": X.format("HZjq0jvbIAA58W4"), "credit": HDK},
    "machine": {"image": X.format("HZjq3ABa8AAD3f7"), "credit": HDK},
    "worker": {"image": X.format("HZjq1bWaUAAQtUc"), "credit": HDK},
    "card": {"image": X.format("HZjq2TlaMAAsNrr"), "credit": HDK},
    "box": {"image": X.format("HZjqx86a0AA-pgA"), "credit": HDK},
    "box2": {"image": X.format("HZjqxHtasAEp9HK"), "credit": HDK},
    "crowd": {"image": X.format("HZjqyxwawAE6QFZ"), "credit": HDK},
    "magnet2": {"image": X.format("HZjqzpoasAAV32S"), "credit": HDK},
    # --- PIB India (X) and Ministry of Heavy Industries (X), same event ---
    "pib_lamp": {"image": X.format("HZkuy-pa4AAuRXM"), "credit": PIB},
    "pib_ribbon": {"image": X.format("HZkuuc-aEAAmTT9"), "credit": PIB},
    "pib_banner": {"image": X.format("HZku9anboAAPyAp"), "credit": PIB},
    "pib_hold": {"image": X.format("HZkvDIAbsAAhBJb"), "credit": PIB},
    "mhi_hold": {"image": X.format("HZlknSbbkAAMV8i"), "credit": MHI},
    "mhi_box": {"image": X.format("HZlknSpbUAA5DeG"), "credit": MHI},
    "mhi_ribbon": {"image": X.format("HZlknSdaMAAXAGi"), "credit": MHI},
    # --- G Kishan Reddy (X): critical minerals symposium, IIT Hyderabad ---
    "gkr1": {"image": X.format("HZfA2uJagAA12Jh"), "credit": "G Kishan Reddy (X) • File photo"},
    "gkr2": {"image": X.format("HZfA4BzaoAA6HIW"), "credit": "G Kishan Reddy (X) • File photo"},
}

def FX(**k): return {"fx": k}

S_WHAT = ("PIB, Ministry of Heavy Industries, 15 Dec 2026 release 2349783 (sintered NdFeB magnets for EV traction motors, wind "
          "turbines, defence systems, medical electronics) ; Al Jazeera 15 Dec 2026 (India imports all of its rare-earth permanent "
          "magnets, 90% from China; rare earths are 17 metals – 15 lanthanides plus scandium and yttrium; used in EVs, smartphones, "
          "electronics and defence equipment) ; PIB Cabinet release 2194684, 26 Nov 2025 (demand met primarily through imports) ; "
          "https://pib.gov.in/PressReleasePage.aspx?PRID=2349783 ; https://www.aljazeera.com/news/2026/12/15/india-opens-rare-earth-magnet-facility-why-that-matters ; "
          "https://pib.gov.in/PressReleasePage.aspx?PRID=2194684 ; https://www.autocarpro.in/news/acma-report-highlights-november-china-rare-earth-risk-134452")
S_CHINA = ("PIB release 2349783 (April 2025 export restrictions and licensing hurdles on magnets from China; joint meeting with the "
           "Ministry of Mines on 17 June 2025) ; Al Jazeera 15 Dec 2026 (seven metals restricted in 2025, end-use declarations; Indian "
           "firms warned auto production could come to a grinding halt; some shipments cleared only after assurances; five more metals "
           "added in October 2025, then paused; China mines at least 60% and processes at least 90%) ; S&P Global 9 Nov 2026 and SMM "
           "9 Nov 2026 (suspension of the October 2025 controls extended from 10 Nov 2026 to 10 Jan 2027; April 2025 controls on "
           "samarium, gadolinium, terbium, dysprosium, lutetium, scandium and yttrium stay in force) ; "
           "https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027 ; "
           "https://news.metal.com/newscontent/CNTOCBN4QTSC2L3BEOVBYILPAZVOOIHVV6INVPY-china-extends-suspension-of-additional-rare-earth-export-controls-until-january-2027 ; "
           "https://www.aljazeera.com/news/2026/12/15/india-opens-rare-earth-magnet-facility-why-that-matters ; "
           "https://pib.gov.in/PressReleasePage.aspx?PRID=2349783")
S_SAND = ("PIB, Rajya Sabha reply 2 Apr 2026 release 2248182 / 2248437 (about 8.52 million tonnes of rare earth oxide resources: 7.23 Mt "
          "in 13.15 Mt of beach-sand monazite, 1.29 Mt in hard-rock deposits in Rajasthan and Gujarat) ; PIB Ministry of Mines 3 Feb 2026 "
          "release 2222902 (139 deposits; 46 critical mineral blocks auctioned) ; Reuters via Yahoo Finance (third-largest reserves, 6.9 "
          "million tons, USGS) ; ANI/LatestLY 29 Dec 2025 (India produced 2,900 t in 2024 vs China 270,000 t) ; Telangana Today/IANS 2 Apr "
          "2026 (low-grade deposits, regulatory constraints, limited processing) ; Ministry of Heavy Industries (X) 25 Mar 2026 (PM in "
          "Parliament) ; https://pib.gov.in/PressReleasePage.aspx?PRID=2248182 ; https://pib.gov.in/PressReleasePage.aspx?PRID=2222902 ; "
          "https://finance.yahoo.com/news/india-targets-rare-earth-permanent-075327788.html ; "
          "https://www.latestly.com/agency-news/business-news-india-ranks-3rd-in-rare-earth-reserves-but-trails-in-production-due-to-structural-bottlenecks-in-mining-report-7255556.html ; "
          "https://telanganatoday.com/india-holds-8-52-million-tonnes-of-rare-earth-resources ; https://x.com/MHI_GoI/status/2036716640495407127")
S_FORT = ("Narendra Modi (X) 15 Aug 2026 ('A Viksit Bharat must also be an Aatmanirbhar Bharat … Semiconductor plants have started, chip exports have begun … critical minerals') https://x.com/narendramodi/status/2088522791654248456 ; PIB 29 Jan 2025 release 2097308 (NCMM: exploration on land and offshore, fast-track approvals, assets abroad, stockpile; customs duty removed on most critical minerals) ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2097308 ; https://www.pmindia.gov.in/en/news_updates/cabinet-approves-national-critical-mineral-mission/ ; Reuters via Angel One 4 Mar 2026 (Japan talks on Rajasthan rare earths) https://www.angelone.in/news/economy/india-japan-discuss-joint-exploration-of-rare-earth-deposits-in-rajasthan ; G Kishan Reddy (X) IIT Hyderabad symposium https://x.com/kishanreddybjp/status/2132385698221281461 ; PIB India (X) 15 Aug 2026, PM's 80th Independence Day address (critical minerals; National Critical Mineral Mission) ; "
          "Ministry of Heavy Industries (X) 15 Aug 2026 (same quote in Hindi) ; https://x.com/PIB_India/status/2088469711243874358 ; "
          "https://x.com/MHI_GoI/status/2088534721106231758")
S_PLAN = ("PIB Cabinet 26 Nov 2025 release 2194684 / 2194687 (Rs 7,280 cr; Rs 6,450 cr sales-linked incentives over five years; Rs 750 cr "
          "capital subsidy; 6,000 MTPA; seven years; oxides to metals to alloys to magnets; consumption to double 2025-2030) ; Business "
          "Standard 26 Nov 2025 ; PIB 29 Jan 2025 release 2097308 (National Critical Mineral Mission: Rs 16,300 cr + Rs 18,000 cr by "
          "PSUs, Rs 34,300 cr over seven years) ; PIB backgrounder 2 Feb 2026 (Budget 2026-27 rare earth corridors in Odisha, Kerala, "
          "Andhra Pradesh, Tamil Nadu) ; PIB India (X) 6 Nov 2026 (Rs 2,814 cr capex scheme, 30% subsidy, two lithium and two nickel "
          "plants) ; Ashwini Vaishnaw (X) 30 Mar 2026 (75 ECMS projects, first rare earth permanent magnet unit approved) ; "
          "https://pib.gov.in/PressReleasePage.aspx?PRID=2194687 ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2097308 ; "
          "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc202622776601.pdf ; "
          "https://www.business-standard.com/economy/news/cabinet-scheme-rare-earth-elements-permanent-magnets-125112600755_1.html ; "
          "https://x.com/PIB_India/status/2118670046390272326 ; https://x.com/AshwiniVaishnaw/status/2038659070304092663")
S_PLANT = ("PIB release 2349783, 15 Dec 2026 (Rs 250 cr; 500 TPA; IDA Bollaram and Pashamylaram, Sangareddy; NFTDC; oxides to coated "
           "magnets; LoI for 1,200 MTPA in Nov 2026; IREL raw material to 2028 plus Sri Lanka and Indonesia; Rs 2,500 cr to 5,000 TPA by "
           "2029 – 2,000 at Bhootpur, 3,000 at Nagpur; sales from January 2027; 25-30% above Chinese prices; margins 7-8% to 10-15%; "
           "attendees) ; HD Kumaraswamy (X) 15 Dec 2026 ('500 TPA today toward 5,000 TPA by 2029') ; Al Jazeera 15 Dec 2026 ; India in "
           "Georgia (X) 9 Dec 2026 (technology of the Nuclear Fuel Complex and NFTDC) ; Business Today 9 Dec 2026 (Kishan Reddy at the "
           "CII Global Mining Summit) ; https://x.com/hd_kumaraswamy/status/2132713033227202599 ; "
           "https://x.com/IndEmbGeorgia/status/2130579067204260113 ; "
           "https://www.businesstoday.in/latest/economy/story/looking-beyond-china-indias-first-rare-earth-magnet-plant-to-open-on-december-14-572136-2026-12-09 ; "
           "https://pib.gov.in/PressReleasePage.aspx?PRID=2349783 ; https://www.aljazeera.com/news/2026/12/15/india-opens-rare-earth-magnet-facility-why-that-matters")
S_MATHS = ("Al Jazeera 15 Dec 2026 (India needs about 4,000 t a year; government estimate 8,200 t by 2030; Midwest prices 25-30% above "
           "Chinese until 2029; Shivani Dhiman, UC Davis: India must build the whole value chain, secure raw materials and midstream "
           "capability) ; PIB release 2349783 (price parity expected at 5,000 TPA; Kumaraswamy: domestic production will scale over three to "
           "four years) ; PIB Cabinet 26 Nov 2025 (demand to double by 2030) ; S&P Global 9 Nov 2026 (pause to 10 Jan 2027) ; "
           "https://www.aljazeera.com/news/2026/12/15/india-opens-rare-earth-magnet-facility-why-that-matters ; "
           "https://pib.gov.in/PressReleasePage.aspx?PRID=2349783 ; https://pib.gov.in/PressReleasePage.aspx?PRID=2194684")
S_YOU = ("PIB release 2349783 ; HD Kumaraswamy (X) 19 Nov 2026 video ('India should aspire to become a credible global supplier of "
         "permanent magnets') ; G Kishan Reddy (X) 10-12 Dec 2026 (rare earth and heavy rare earth deposits in Rajasthan) ; All India Radio "
         "/ newsonair 10 Dec 2026 and GKToday 10 Dec 2026 (Pravasi Rajasthani Diwas, newly identified rare earth reserves) ; G Kishan Reddy "
         "(X) IIT Hyderabad Australia-India Critical Minerals Research Hub symposium ; https://x.com/hd_kumaraswamy/status/2123388961653751957 ; "
         "https://x.com/kishanreddybjp/status/2131748225648664848 ; "
         "https://newsonair.gov.in/pravasi-rajasthani-diwas-celebrated-in-jaipur-governor-haribhau-bagde-cm-bhajan-lal-sharma-inaugurate-event/ ; "
         "https://www.gktoday.in/second-pravasi-rajasthani-diwas-draws-diaspora-investment/ ; https://x.com/kishanreddybjp/status/2132385698221281461")

CH = [
 ch("INDIA", "Hyderabad, Telangana", "The magnet in your pocket", "Act one. The magnet in your pocket.",
    "100%", "magnets imported", ["Smaller than a matchbox", "Inside every EV motor", "Nine in ten from China"], S_WHAT, [
   ("Picture a grey block of metal, smaller than a matchbox.", "hold"),
   ("Hold two of them close and you will struggle to pull them apart.", FX(type="title", kicker="Neodymium • Iron • Boron", text="The strongest permanent magnet")),
   ("This is a rare earth permanent magnet, and your life quietly runs on it.", "pib_hold"),
   ("It spins the motor of an electric scooter, it moves the speaker in your phone, and it turns the giant wind turbines on our coasts.", FX(type="title", kicker="Where it hides", text="EVs • Phones • Wind • Defence")),
   ("It goes into defence systems and aircraft, and into the electronics of hospital machines.", "box"),
   ("The secret is in its name: a family of seventeen metals called rare earths.", FX(type="number", value=17, label="rare earth elements", sub="15 lanthanides + scandium + yttrium", kicker="The family")),
   ("Neodymium is the star of that family, and it makes the strongest magnets known to industry.", "worker"),
   ("Its powder is mixed with iron and boron, pressed into shape and baked at very high heat, which is why engineers call it a sintered magnet.", "machine"),
   ("Without it, the electric vehicle future that India is betting on would simply stall.", FX(type="title", kicker="Why it matters", text="No magnet, no EV")),
   ("Here is the problem.", FX(type="title", kicker="The problem", text="Made in India? No.")),
   ("Until now, India did not make these magnets at commercial scale at all.", FX(type="number", value=100, suffix="%", label="of India's rare earth magnets imported", sub="before the Hyderabad plant", kicker="Dependence")),
   ("Close to nine out of every ten came from one country: China.", FX(type="ring", value=90, suffix="%", label="of India's magnet imports from China", sub="Al Jazeera, industry estimates", kicker="One supplier")),
   ("For years, nobody outside the factories noticed, because the magnets kept arriving, cheap and on time.", "card"),
   ("Then, one spring, the tap was turned.", FX(type="title", kicker="Coming up", text="The day the tap tightened")),
 ]),
 ch("WORLD", "Beijing and New Delhi", "The day the tap tightened", "Act two. The day the tap tightened.",
    "7", "metals restricted", ["April 2025 curbs", "Car plants worried", "Pause ends January 2027"], S_CHINA, [
   ("April of last year: China placed seven rare earth metals under export control.", FX(type="number", value=7, label="rare earth metals under Chinese export control", sub="samarium • gadolinium • terbium • dysprosium • more", kicker="April 2025")),
   ("Overnight, magnets could leave China only with a special licence, and buyers had to explain exactly how they would be used.", FX(type="title", kicker="New rules", text="Licence • End-use declaration")),
   ("Factories that build electric scooters and cars suddenly found their next shipment of magnets held up.", "box2"),
   ("Indian carmakers and component makers warned that their assembly lines could grind to a halt within weeks as stocks ran low.", FX(type="title", kicker="Industry warning", text="Assembly lines at risk")),
   ("New Delhi moved fast: the Heavy Industries and Mines ministries met industry in a joint meeting to find a way out.", "mhi_ribbon"),
   ("Some shipments were cleared only after Indian buyers gave assurances on how the magnets would be used.", FX(type="title", kicker="The price of supply", text="Conditions attached")),
   ("A few months later, China added five more rare earth metals to its list.", FX(type="number", value=12, **{"from": 7}, label="rare earth metals on China's control lists", sub="five added in October 2025", kicker="Then")),
   ("After a trade truce with America, those new curbs were paused, not cancelled.", FX(type="title", kicker="Paused", text="Not cancelled")),
   ("And that pause now runs only until the tenth of January.", FX(type="timeline", title="China's rare earth curbs", items=[["Apr 2025", "7 metals controlled"], ["Oct 2025", "5 more added"], ["Nov 2025", "New curbs paused"], ["10 Jan 2027", "Pause ends"]], active=3)),
   ("Why does one country hold so much power?", FX(type="title", kicker="The real question", text="Why China?")),
   ("Over decades, China built mines, refineries and magnet factories at a scale no one else matched, while the rest of the world bought the cheap result.", FX(type="title", kicker="Decades of building", text="Mines • Refineries • Factories")),
   ("China mines at least six of every ten tonnes of rare earths in the world.", FX(type="ring", value=60, suffix="%", label="of world rare earth mining", sub="at least • China", kicker="Mining")),
   ("It refines at least nine of every ten, and that refining step is the real choke point.", FX(type="ring", value=90, suffix="%", label="of world rare earth processing", sub="at least • China", kicker="Processing")),
   ("Watch how the government itself explains that risk, and its answer.", ("pib_proc", 12)),
 ]),
 film("New Delhi", "Where the world's minerals are processed", "How the government explains the processing risk.", "pib_proc", 0, 88,
      "In this official explainer, the Press Information Bureau says the processing of critical minerals is concentrated in just a few places, putting supply chains at risk, and explains the government's new scheme to build processing plants in India.",
      S_CHINA, tag="OFFICIAL FILM"),
 ch("INDIA", "Kerala, Odisha and Rajasthan", "Rich in sand, poor in magnets", "Act three. Rich in sand, poor in magnets.",
    "8.52 MT", "rare earth oxide resources", ["Third-largest reserves", "Beach sands of the south", "Tiny production"], S_SAND, [
   ("Here is the twist: India is not poor in rare earths.", FX(type="title", kicker="The twist", text="India sits on a treasure")),
   ("The government told Parliament that India holds about eight and a half million tonnes of rare earth oxides.", FX(type="number", value=8.52, dec=2, suffix=" MT", label="rare earth oxide resources in India", sub="Atomic Minerals Directorate • Rajya Sabha reply", kicker="Resources")),
   ("Most of it lies in the black beach sands of Kerala, Tamil Nadu, Andhra Pradesh and Odisha.", FX(type="versus", title="Where India's rare earths lie", left=["7.23 MT", "BEACH SANDS"], right=["1.29 MT", "HARD ROCK"], note="Rajya Sabha reply, April 2026")),
   ("The rest sits in hard rock in Rajasthan and Gujarat, where scientists of the Department of Atomic Energy found three deposits.", "gkr2"),
   ("In all, the Atomic Minerals Directorate has mapped one hundred and thirty-nine rare earth deposits across the country.", FX(type="number", value=139, label="rare earth deposits mapped in India", sub="136 beach-sand + 3 hard-rock deposits", kicker="Mapped")),
   ("By the United States Geological Survey's count, that is the third-largest reserve on the planet.", FX(type="number", value=3, prefix="NO. ", label="India's rank in rare earth reserves", sub="after China and Brazil • USGS", kicker="World ranking")),
   ("Yet India produced only about two thousand nine hundred tonnes of rare earths in a year.", FX(type="number", value=2900, suffix=" T", label="rare earths produced by India", sub="2024 • under 1% of the world • USGS", kicker="Production")),
   ("In the same year, China produced about two hundred and seventy thousand tonnes, nearly a hundred times more.", FX(type="number", value=270000, suffix=" T", label="rare earths produced by China", sub="2024 • USGS", kicker="China")),
   ("Why the gap?", FX(type="title", kicker="Why the gap", text="Grade • Rules • Refining")),
   ("Our beach sands carry monazite, which also holds thorium, a nuclear material, so mining has long been tightly controlled.", FX(type="title", kicker="Monazite", text="Rare earths + thorium")),
   ("The deposits are low grade, and India built almost no plants to turn oxides into metal and magnets.", "pib_banner"),
   ("So India dug up the sand, but bought the finished magnet from abroad.", FX(type="title", kicker="The paradox", text="Sand at home, magnets from abroad")),
   ("Now the government is opening up: forty-six critical mineral blocks, including rare earth blocks, have already been auctioned.", FX(type="number", value=46, label="critical mineral blocks auctioned", sub="including rare earth blocks", kicker="Opening up")),
   ("In Parliament, the Prime Minister put it in one line.", ("pm_parl", 2)),
 ]),
 film("New Delhi", "In Parliament", "Prime Minister Narendra Modi in Parliament.", "pm_parl", 0, 9.85,
      "In this official video, Prime Minister Narendra Modi tells Parliament that big steps are being taken to reduce foreign dependence in rare earth minerals.",
      S_SAND, tag="IN THEIR OWN WORDS", speaker={"name": "Narendra Modi", "role": "Prime Minister • Parliament"}),
 ch("INDIA", "New Delhi", "From the Red Fort", "Act four. From the Red Fort.",
    "34,300", "crore mission", ["National mission", "Deals abroad", "Trust in India"], S_FORT, [
   ("He took the same message to the ramparts of the Red Fort on Independence Day.", ("pm_fort", 8)),
   ("A developed India, he said, must also be a self-reliant India.", FX(type="quote", text="A Viksit Bharat must also be an Aatmanirbhar Bharat.", name="Narendra Modi", role="Prime Minister • Independence Day")),
   ("He pointed to semiconductors, where chip plants have started and the first chip exports have begun.", ("pm_fort", 12)),
   ("Then he turned to the next frontier: the Prime Minister said all of modern technology now depends on critical minerals.", ("pm_fort", 24)),
   ("He spoke of a national mission to find them, and of agreements with many countries to secure them.", ("pm_fort", 28)),
   ("That National Critical Mineral Mission was approved by the Cabinet in January last year.", FX(type="number", value=34300, prefix="Rs ", suffix=" CR", label="National Critical Mineral Mission", sub="Rs 16,300 cr government + Rs 18,000 cr by PSUs", kicker="Seven years")),
   ("It will explore for minerals on land and offshore, speed up mining approvals, and help Indian companies buy mineral assets abroad.", FX(type="title", kicker="The mission", text="Explore • Mine • Buy abroad")),
   ("It also proposes a national stockpile, so that India is never caught empty-handed again.", FX(type="title", kicker="Insurance", text="A national stockpile")),
   ("Customs duty on most critical minerals had already been removed to make them cheaper to bring in.", FX(type="number", value=0, suffix="%", label="customs duty on most critical minerals", sub="removed in the Union Budget 2024-25", kicker="Duty")),
   ("Mines Minister G Kishan Reddy has been lining up partners, including an Australia-India critical minerals research hub at IIT Hyderabad.", "gkr2"),
   ("Japan, too, has held talks with India on mining the hard-rock rare earths of Rajasthan.", FX(type="title", kicker="Partners", text="Australia • Japan")),
   ("Listen to the Prime Minister in his own words.", ("pm_fort", 32)),
 ]),
 film("Red Fort, New Delhi", "Critical minerals", "Prime Minister Narendra Modi on critical minerals, from the Red Fort.", "pm_fort", 0, 39.5,
      "In this official video from the Red Fort, Prime Minister Narendra Modi says all technology depends on critical minerals, and that India has launched a national mission and is signing agreements with many countries.",
      S_FORT, tag="IN THEIR OWN WORDS", speaker={"name": "Narendra Modi", "role": "Prime Minister • Independence Day, Red Fort"}),
 ch("INDIA", "New Delhi", "Seven thousand two hundred and eighty crore", "Act five. Seven thousand two hundred and eighty crore.",
    "Rs 7,280 CR", "magnet scheme", ["6,000 tonnes a year", "Mine to magnet", "Rare earth corridors"], S_PLAN, [
   ("Speeches need money behind them.", FX(type="title", kicker="The plan", text="Mine to magnet")),
   ("In November last year, the Union Cabinet chaired by Prime Minister Modi took the big decision.", ("pm_fort", 20)),
   ("It approved a seven thousand two hundred and eighty crore rupee scheme, the first of its kind, only for rare earth magnets.", FX(type="number", value=7280, prefix="Rs ", suffix=" CR", label="scheme for rare earth magnets", sub="Union Cabinet • November 2025", kicker="The big decision")),
   ("Six thousand four hundred and fifty crore goes as incentives on every magnet sold, for five years, and seven hundred and fifty crore helps build the factories.", FX(type="versus", title="Where the money goes (Rs crore)", left=["6,450", "SALES INCENTIVES"], right=["750", "CAPITAL SUBSIDY"], note="PIB, Union Cabinet")),
   ("The goal is six thousand tonnes of magnets a year, made in India, from start to finish.", FX(type="number", value=6000, suffix=" T", label="magnets a year, made in India", sub="target capacity under the scheme", kicker="Target")),
   ("Start to finish means oxide to metal, metal to alloy, and alloy to the finished magnet.", FX(type="timeline", title="Mine to magnet", items=[["Oxide", "from sand"], ["Metal", "refined"], ["Alloy", "NdFeB"], ["Magnet", "finished"]], active=3)),
   ("The incentive is paid only on magnets actually sold, so public money follows real production, not promises.", FX(type="title", kicker="Sales-linked", text="Paid per magnet sold")),
   ("The scheme backs fully integrated plants that do all four steps in India, not ones that simply assemble imported parts.", "pib_hold"),
   ("Why now? The government expects India's use of these magnets to double by the end of this decade.", FX(type="number", value=2, suffix="X", label="India's magnet demand by 2030", sub="Union Cabinet estimate", kicker="Demand")),
   ("This year's Budget went further, with dedicated rare earth corridors in Odisha, Kerala, Andhra Pradesh and Tamil Nadu.", FX(type="title", kicker="Budget 2026-27", text="Rare earth corridors")),
   ("Another two thousand eight hundred and fourteen crore rupees will help build plants to process lithium and nickel.", FX(type="number", value=2814, prefix="Rs ", suffix=" CR", label="critical mineral processing scheme", sub="4 plants • 30% capital subsidy", kicker="Lithium • Nickel")),
   ("And under the electronics components scheme, the first magnet unit was cleared too.", ("av", 4)),
   ("Electronics and IT Minister Ashwini Vaishnaw was proud of one detail.", ("av", 14)),
 ]),
 film("New Delhi", "Our own technology", "Electronics and IT Minister Ashwini Vaishnaw.", "av", 0, 27,
      "In this official video, Minister Ashwini Vaishnaw says the first rare earth permanent magnet unit has been approved, built on the company's own technology by a group of IIT Kanpur graduates.",
      S_PLAN, tag="IN THEIR OWN WORDS", speaker={"name": "Ashwini Vaishnaw", "role": "Minister of Electronics and IT"}),
 ch("INDIA", "IDA Bollaram, Hyderabad", "Inside Bollaram", "Act six. Inside Bollaram.",
    "500 T", "a year to start", ["Opened on 14 December", "Sales from January", "5,000 tonnes by 2029"], S_PLANT, [
   ("Now come to an industrial estate on the edge of Hyderabad.", "banner"),
   ("Marigold petals, a traditional lamp, a yellow ribbon, and behind them, India's first commercial-scale rare earth magnet plant.", "lamp"),
   ("Heavy Industries and Steel Minister H D Kumaraswamy cut that ribbon on the fourteenth of December.", "ribbon"),
   ("The plant belongs to Midwest Energy, and it cost about two hundred and fifty crore rupees.", FX(type="number", value=250, prefix="Rs ", suffix=" CR", label="investment in the Hyderabad plant", sub="Midwest Energy • IDA Bollaram", kicker="The plant")),
   ("It starts with five hundred tonnes of magnets a year.", FX(type="number", value=500, suffix=" T", label="magnets a year, phase one", sub="sintered neodymium-iron-boron", kicker="Capacity")),
   ("The technology is Indian, developed with the government's Non-Ferrous Materials Technology Development Centre in Hyderabad.", "machine"),
   ("The raw oxides come from the state-run Indian Rare Earths Limited, locked in until twenty twenty-eight, with more from Sri Lanka and Indonesia.", FX(type="title", kicker="Raw material", text="IREL • Sri Lanka • Indonesia")),
   ("The first magnets go on sale in January.", FX(type="timeline", title="The Hyderabad plant", items=[["14 Dec 2026", "Inaugurated"], ["Jan 2027", "Sales begin"], ["2028", "IREL supply locked"], ["2029", "5,000 T a year"]], active=1)),
   ("Under the national scheme, the company has also won a letter of intent for twelve hundred tonnes a year.", FX(type="number", value=1200, suffix=" T", label="a year under the Rs 7,280 cr scheme", sub="letter of intent, Ministry of Heavy Industries", kicker="Next step")),
   ("It plans two more plants: two thousand tonnes a year at Bhootpur in Telangana, and three thousand at Nagpur in Maharashtra.", FX(type="versus", title="Two more plants (tonnes a year)", left=["2,000", "BHOOTPUR, TELANGANA"], right=["3,000", "NAGPUR, MAHARASHTRA"], note="Company plan, PIB")),
   ("The company expects its margins to grow with size, from about seven or eight per cent today to between ten and fifteen per cent.", FX(type="number", value=15, **{"from": 8}, suffix="%", label="operating margin expected at scale", sub="up from 7-8% at the start • PIB", kicker="Margins")),
   ("The aim is five thousand tonnes a year by twenty twenty-nine.", FX(type="number", value=5000, **{"from": 500}, suffix=" T", label="a year by 2029", sub="about Rs 2,500 cr more investment", kicker="Ten times bigger")),
   ("At the opening, the minister held one of the very first Indian-made magnets in his hand, as the workers who made it looked on.", "mhi_hold"),
   ("Here is how he sees the bigger goal.", ("hdk", 2)),
 ]),
 film("New Delhi", "Not just import substitution", "Heavy Industries Minister H D Kumaraswamy.", "hdk", 0, 33.5,
      "In this official video, Minister H D Kumaraswamy says India's ambition should not stop at replacing imports, and that India should aim to become a credible global supplier of permanent magnets.",
      S_PLANT, tag="IN THEIR OWN WORDS", speaker={"name": "H D Kumaraswamy", "role": "Minister of Heavy Industries and Steel"}),
 ch("INDIA", "Hyderabad and New Delhi", "The honest maths", "Act seven. The honest maths, and what it means for you.",
    "25-30%", "dearer than China", ["Small start", "Costly at first", "Scale by 2029"], S_MATHS + " ; " + S_YOU, [
   ("So, is the problem solved?", FX(type="title", kicker="The real question", text="Problem solved?")),
   ("Not yet, and the numbers say why.", "box2"),
   ("India already uses about four thousand tonnes of these magnets a year, eight times what the new plant can make in its first phase.", FX(type="versus", title="Need versus supply (tonnes a year)", left=["4,000", "INDIA'S NEED"], right=["500", "NEW PLANT, PHASE ONE"], note="Al Jazeera, PIB")),
   ("The first Indian magnets also cost twenty-five to thirty per cent more than Chinese ones, the company says.", FX(type="number", value=30, suffix="%", label="costlier than Chinese magnets", sub="25-30% at first • parity expected at 5,000 T", kicker="Price gap")),
   ("Experts add a warning: a magnet factory is only the last step, and India still has to build mining and refining in between.", FX(type="title", kicker="Expert view", text="Build the whole chain")),
   ("And the clock is ticking, because China's pause on its newest curbs ends on the tenth of January.", FX(type="title", kicker="Deadline", text="10 January 2027")),
   ("The minister's own estimate is three to four years before Indian output meets industry's core needs.", FX(type="number", value=4, suffix=" YRS", label="to meet industry's core needs", sub="3-4 years • Kumaraswamy", kicker="Timeline")),
   ("And what does all this mean for you?", "crowd"),
   ("The scooter or car you buy, the phone in your hand, and the power from a wind farm all depend on this magnet.", FX(type="title", kicker="For you", text="Scooter • Car • Phone • Power")),
   ("When supply is made at home, a decision in another capital cannot stop an Indian assembly line.", "pib_ribbon"),
   ("Mines Minister G Kishan Reddy says new rare earth deposits in Rajasthan can turn the state into a hub for processing and manufacturing.", "gkr1"),
   ("Not long ago, India made none of these magnets at commercial scale.", FX(type="number", value=0, label="magnets made at commercial scale", sub="before the Hyderabad plant", kicker="Then")),
   ("Soon, five hundred tonnes a year will roll out of Hyderabad, with ten times that planned.", FX(type="number", value=5000, **{"from": 500}, suffix=" T", label="tonnes a year planned by 2029", sub="from 500 tonnes today", kicker="Next")),
   ("The magnet is small, but the race to make it is one of the biggest of our time.", "magnet2"),
 ]),
]

if __name__ == "__main__":
    d = feature(1, "rare_earth_magnets", "Rare earth magnets: India takes on China", "VNN Special",
                "The motor in every electric scooter runs on a magnet smaller than a matchbox. Until a factory near Hyderabad, India did not make a single one at commercial scale, and nine in ten came from China. In this VNN Special: why one country holds the key, what India is spending to break that grip, and what it means for your car, your phone and your power.",
                CH, MEDIA, youtube={
                    'title': "India's First Rare Earth Magnet Plant Explained: Can India Break China's Grip? | VNN Special",
                    'hook': "CHINA'S MAGNET GRIP", 'hook2': 'INDIA STARTS MAKING ITS OWN',
                    'first': "India's first rare earth permanent magnet plant explained: the Hyderabad factory opened by H D Kumaraswamy, the ₹7,280 crore scheme, China's export curbs and the January pause deadline, India's 8.52 million tonnes of rare earths, and what it means for EVs, phones and defence.",
                    'tags': ['rare earth magnets India', 'India first rare earth magnet plant', 'rare earth permanent magnet Hyderabad', 'Midwest Energy rare earth', 'Kumaraswamy rare earth', 'China rare earth export ban India', 'REPM scheme 7280 crore', 'National Critical Mineral Mission', 'rare earth explained', 'neodymium magnet India', 'EV motor magnet', 'India vs China rare earth', 'critical minerals India', 'PM Modi critical minerals', 'rare earth corridors budget'],
                    'hashtags': ['#RareEarth', '#AatmanirbharBharat', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (20 Dec 2026): rare earth / India's first magnet plant ≈ 1.6M in under a week – Ranveer Allahbadia 'Can India Break China's 40-Year Rare Earth Monopoly?' 694K/4 d; Coffee With Sumeet Jaiswal 'Secret Magnet Plant' 197K/1 d; 'India discovered something in its salt deposits' 198K/5 d; ANI Kumaraswamy update 116K/4 d; Study Glows 91K/4 d; Angel investments 'January 10' 87K/3 d; X: Al Jazeera English 51.6K views",
                })
    d["feature"].update(made="20 Dec 2026", facts_as_of="20 Dec 2026 (Hyderabad plant inaugurated 14 Dec 2026, sales from January 2027; China's paused curbs run to 10 Jan 2027)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "1_rare_earth_magnets.json"), "w"), ensure_ascii=False, indent=1)
