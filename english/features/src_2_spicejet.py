"""VNN Special 2 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: SpiceJet grounded – the airline that stopped flying, and what India's airline crisis means for passengers.
Arc: the day the planes stood still (zero flights, DGCA schedule cut, pause to 17 Dec, extended to 31 Dec, the Ministry's passenger cell) ->
the airline that refused to die (2005 launch, Dec 2014 fuel grounding, 2015 rescue, Jet's fall, 737 MAX, losses) -> the
boom around it (74 -> 164 airports, third-largest domestic market, UDAN; minister in Lok Sabha) -> the graveyard
(Kingfisher, Jet, Go First, 11 carriers in a decade) -> two Decembers (IndiGo Dec 2025 and the Ministry's fare caps,
refunds, 10% curtailment; minister on affordable fares) -> the people on the ground (passengers, refunds, staff, the
FY26 accounts, auditor, BSE, SEBI; objections: traders' body CTI, concentration) -> what next for your fare (two
airlines carry nine in ten flyers, UDAN's role in the minister's words, the 17 Dec deadline, what to do).

Trend signal (14 Dec 2026, YouTube search, this week, sorted by views): The Deshbhakt 'Has India's Aviation Dream Turned Into A
Nightmare? | Crisis Deeper Than SpiceJet?' 1.90M/5 d; Think School 'WTF Is Wrong With SpiceJet? | How an Airline Bought for Rs 2
Is on the Verge of Collapse Again' 1.15M/5 d; StudyIQ 'SpiceJet crisis: India's aviation market in trouble?' 526K/5 d; RJ Raunac
354K/4 d; Telangana Eye 324K/3 d; Harsh Solanki 'New Airline in India?' 217K/3 d (~4.5M in five days). Bigger but not chosen:
Army HQ 3D (Special 1), Gukesh-Sindarov World Championship (decided 10 Dec, title lost – no official Indian voice), India-Canada
CEPA (Special 14, refresh), Tamil Nadu temple row (communal), IND v SL cricket.

Official voices (films, checked on 6-second contact sheets and with speech-to-text):
 - Civil Aviation Minister Ram Mohan Naidu Kinjarapu, Lok Sabha, Bharatiya Vayuyan Vidheyak 2024 (his own X video, 9 Aug 2024,
   Ministry of Civil Aviation graphics; 4.5-39.5 s: 74 -> 157 airports, third-largest market, design/make/export planes).
 - Same, first Question Hour as minister (his own X video, 25 Jul 2024; 101-117 s: affordable fares, 1,200 aircraft on order).
 - Same, Lok Sabha Question Hour on UDAN (his own X video, 3 Apr 2025, MoCA graphics; 24.5-121.5 s: UDAN kick-starts routes,
   extended 10 years, 120 new destinations).
No owner-uploaded video of the minister on SpiceJet exists (all are agency clips – banned, rule 4z): his 8 and 10 Dec 2026
words are quote cards. SpiceJet's own photos (its X account) for the airline; no outlet pictures.
"""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
RMN = "Ram Mohan Naidu Kinjarapu (X) • File photo"
MOCA = "MoCA_GoI (X) • File photo"
NM = "Narendra Modi (X) • File photo"
SJ = "SpiceJet (X) • File photo"
MEDIA = {
    # --- films: the minister's own uploads ---
    # RamMNK (X) 9 Aug 2024, 87 s vertical, MoCA graphics 'Bharatiya Vayuyan Vidheyak 2024': Lok Sabha reply (English)
    "vayuyan": {"image": V.format("amplify_video/1821890698440011776/vid/avc1/1080x1920/3bvQLSEQulSsDr-M.mp4"), "credit": "Ram Mohan Naidu Kinjarapu (X) • Lok Sabha video"},
    # RamMNK (X) 25 Jul 2024, 140 s, Sansad TV Question Hour feed; 101-117 s minister on affordable fares (66-70 s has a
    # rally cutaway – never used)
    "qh": {"image": V.format("ext_tw_video/1816435330607923200/pu/vid/avc1/1280x720/bII74NIIpwjz9Uxr.mp4"), "credit": "Ram Mohan Naidu Kinjarapu (X) • Lok Sabha video"},
    # RamMNK (X) 3 Apr 2025, 125 s vertical, MoCA 'Question / Answer' graphics: UDAN reply; minister from 24.5 s
    "udan": {"image": V.format("amplify_video/1907721353743974400/vid/avc1/1080x1920/gHcoR36De6zFRkyg.mp4"), "credit": "Ram Mohan Naidu Kinjarapu (X) • Lok Sabha video"},
    # RamMNK (X) 9 Dec 2026: India's first A350-1000 (Air India) arrives, 28 s
    "a350": {"image": V.format("amplify_video/2130610721948061696/vid/avc1/1920x1080/HTp-io2RT_d1F1eS.mp4"), "credit": "Ram Mohan Naidu Kinjarapu (X) • File video"},
    # --- photos ---
    # RamMNK (X) 9 Feb 2026: review meeting with MoCA, AAI and DGCA officials at the Ministry
    "rv1": {"image": X.format("HAumchOacAA1o2c"), "credit": RMN},
    "rv2": {"image": X.format("HAumchyboAAzwLU"), "credit": RMN},
    "rv3": {"image": X.format("HAumch9akAATVV-"), "credit": RMN},
    "rv4": {"image": X.format("HAumceTboAAtQOw"), "credit": RMN},
    # RamMNK (X) 28 Feb 2026: review meeting with MoCA, DGCA, AAI, airlines
    "me1": {"image": X.format("HCQEXT6bYAAKFMo"), "credit": RMN},
    "me2": {"image": X.format("HCQEXT2bEAIPklb"), "credit": RMN},
    # MoCA_GoI (X) 9 Dec 2025: high-level review of the IndiGo disruption
    "ig1": {"image": X.format("G7s7AsebUAApbp3"), "credit": MOCA},
    "ig2": {"image": X.format("G7s7AscbsAAubJC"), "credit": MOCA},
    "ig3": {"image": X.format("G7s7AsebsAALTBa"), "credit": MOCA},
    # RamMNK (X) 9 Dec 2025: IndiGo's top management summoned to the Ministry
    "in1": {"image": X.format("G7us7oCaIAAFgMr"), "credit": RMN},
    "in2": {"image": X.format("G7us7oAb0AADJxZ"), "credit": RMN},
    # sansad_tv (X) 6 Dec 2025: the Ministry's fare-cap order (document)
    "farecap": {"image": X.format("G7e2ZfhaYAA6Q9v"), "credit": "SansadTV (X) • MoCA order", "textimg": True},
    # Narendra Modi (X) 8 Oct 2025: Navi Mumbai International Airport, Phase 1
    "nm1": {"image": X.format("G2vyKg0XUAAH3FZ"), "credit": NM},
    "nm2": {"image": X.format("G2vyMmdX0AATBdV"), "credit": NM},
    "nm3": {"image": X.format("G2vyPUAXUAAw_27"), "credit": NM},
    "nm4": {"image": X.format("G2vyUKkXUAA1c2W"), "credit": NM},
    # Narendra Modi (X) 27 Mar 2026: Noida International Airport, Jewar (terminal)
    "no1": {"image": X.format("HEaay91akAAc_py"), "credit": NM},
    "no2": {"image": X.format("HEabSlEa4AAHoe0"), "credit": NM},
    "no4": {"image": X.format("HEabUpcbkAAWiXu"), "credit": NM},
    # PIB Civil Aviation (X) 4 Jul 2026: PM launches Viksit UDAN, Jodhpur terminal
    "jo1": {"image": X.format("HMYKz9WbIAAfetQ"), "credit": "M/o Civil Aviation, India (X) • File photo • Narendra Modi"},
    "jo3": {"image": X.format("HMYK1OQbsAATQqA"), "credit": "M/o Civil Aviation, India (X) • File photo • Narendra Modi"},
    "jo4": {"image": X.format("HMYK1uEacAAQ0Ny"), "credit": "M/o Civil Aviation, India (X) • File photo"},
    # Narendra Modi (X) 1 Feb 2026: Halwara airport terminal
    "hw1": {"image": X.format("HAEy0uUa4AEsYyV"), "credit": NM},
    # MoCA_GoI (X) UDAN cards (27 Apr 2026: 665 routes, 95 airports; 13 Apr 2026: next decade)
    "ud1": {"image": X.format("HG6UBsrbEAAjeM9"), "credit": MOCA, "textimg": True},
    "ud2": {"image": X.format("HFwyBYJaoAADbvJ"), "credit": MOCA, "textimg": True},
    # AAI (X) 22 Sep 2026: UDAN MoUs with 21 States/UTs, minister speaking
    "aa1": {"image": X.format("HS0quc0bAAAgT97"), "credit": "Airports Authority of India (X) • File photo"},
    "aa3": {"image": X.format("HS0q1u5akAAyuBS"), "credit": "Airports Authority of India (X) • File photo"},
    # RamMNK (X) 6 Dec 2026: Guwahati hub-and-spoke launch
    "gw1": {"image": X.format("HY2vumibAAAO7Fo"), "credit": RMN},
    "gw4": {"image": X.format("HY2vumpaEAAeIpv"), "credit": RMN},
    # SpiceJet (X) own posts: crew and families on board (25 Aug 2025), special flights card (6 Mar 2026),
    # additional flights card (5 Dec 2025)
    "sj_fam": {"image": X.format("GzMpikZW8AA5zEx"), "credit": SJ},
    "sj_crew": {"image": X.format("GzMpikVWcAASMcf"), "credit": SJ},
    "sj_kid": {"image": X.format("GzMpikTX0AAMcjU"), "credit": SJ},
    "sj_card": {"image": X.format("HCvq8GDbAAAHpK9"), "credit": SJ, "textimg": True},
    "sj_more": {"image": X.format("G7ZwxZ_bYAAM82F"), "credit": SJ, "textimg": True},
}

def FX(**k): return {"fx": k}

S_NOW = ("https://www.siasat.com/from-66-flights-to-0-cash-crunch-forces-spicejet-to-halt-operations-3592938/ (3 Dec 2026: zero flights; DGCA cut "
         "the approved schedule from 66 to 20 a day) ; https://www.khaleejtimes.com/business/aviation/spicejet-no-commercial-flights-december-3-2026 "
         "(66 to 20; no scheduled flights on 3 Dec) ; https://livefromalounge.com/spicejets-operations-grind-to-a-halt-as-financial-crisis-deepens/ "
         "(last flight SG 254 Kolkata-Delhi 2 Dec; 30 Nov meeting chaired by the minister) ; https://swarajyamag.com/news-brief/centre-directs-spicejet-to-operate-all-dgca-approved-flights-without-cancellations-restart-dubai-services "
         "(30 Nov meeting: Secretary Samir Sinha, DGCA chief; operate all approved flights, restart Dubai) ; "
         "https://www.business-standard.com/companies/news/sebi-probing-spicejet-over-disclosure-lapses-possible-fund-misuse-126121100403_1.html "
         "(once India's second-largest airline; paused to 17 Dec; BSE suspension) ; https://en.wikipedia.org/wiki/SpiceJet (pause from 4/5 Dec, "
         "extended on 10-11 Dec to 17 Dec, charters continue) ; https://www.thedailyjagran.com/india/news/spicejet-crisis-govt-gives-airline-time-to-get-back-on-track-plans-refund-cell-how-passengers-can-get-money-back-10339157 "
         "(minister 8 Dec: 'We have given SpiceJet some time … Protecting passenger interest is our priority … special cell') ; "
         "https://www.republicworld.com/business/protecting-passenger-interest-is-our-priority-centre-gives-spicejet-until-december-10-to-fix-operations-2026-12-08-142843 ; "
         "https://www.goodreturns.in/news/spicejet-flight-cancellations-flights-suspended-tickets-cancelled-how-passengers-can-claim-refunds-1553079.html "
         "(minister 10 Dec: 'whatever rights are for the passengers, they have to be guarded') ; https://newsonair.gov.in/government-is-working-to-ensure-that-spicejet-resumes-its-operations-civil-aviation-minister-ram-mohan-naidu/ "
         "(10 Dec: Government working to ensure SpiceJet resumes; DGCA granted time)" + " ; Refresh 18 Dec 2026: pause extended to 31 Dec 2026 (reported 15 Dec, PTI sources) – https://www.oneindia.com/india/spicejet-extends-scheduled-flight-suspension-till-31-december-amid-financial-crisis-8289743.html ; https://www.thehansindia.com/news/national/spicejet-extends-flight-suspension-until-december-31-amid-financial-crisis-1151888 ; https://www.siasat.com/spicejet-grounds-flights-till-december-31-amid-cash-crunch-woes-3601901/amp/")
S_HIST = ("https://openthemagazine.com/business/bse-suspends-trading-in-spicejet-shares-why-does-the-airline-plunge-into-crisis-again-and-again-explained "
          "(first flight Delhi-Ahmedabad 23 May 2005; ModiLuft roots; Ajay Singh back 2015; 737 MAX grounding took 13 aircraft in Mar 2019; "
          "Jet stopped in Apr 2019) ; https://en.wikipedia.org/wiki/SpiceJet (Maran control 2010, sold back to Ajay Singh Jan 2015; took over "
          "about 30 aircraft grounded by Jet in 2019) ; https://www.business-standard.com/amp/article/news-cm/spicejet-slumps-on-buzz-flights-grounded-as-oil-companies-stop-fuel-supply-114121700532_1.html "
          "(17 Dec 2014: all flights cancelled, fuel companies stopped supply over Rs 14 crore dues) ; "
          "https://www.business-standard.com/article/news-cm/spicejet-turns-volatile-after-resumption-of-flight-schedules-114121800295_1.html "
          "(18 Dec 2014 normal schedule resumed) ; https://www.5paisa.com/blog/can-ajay-singh-turn-spicejets-fortunes-around-one-more-time "
          "(FY15 loss Rs 687 cr; turnaround) ; https://theprint.in/economy/spicejet-the-last-ailing-low-cost-carrier-mounts-another-comeback-its-not-all-clear-skies-though/2363704 "
          "(profit Rs 4.5 bn FY16; losses FY20-FY23; 'an airline that refuses to die') ; https://www.business-standard.com/companies/news/indigo-records-a-marginal-dip-in-domestic-market-share-in-october-123111600895_1.html (5% share Oct 2023)")
S_BOOM = ("https://www.civilaviation.gov.in/sites/default/files/2026-04/annual-report-english-2025-moca.pdf (74 airports in 2014 to 164 in "
          "2025; Datia, Satna, Purnea, Navi Mumbai started in 2025) ; https://www.civilaviation.gov.in/index.php/node/7357 (74 -> 164) ; "
          "https://theprint.in/economy/indias-civil-aviation-sector-on-sustained-growth-trajectory-says-survey/2839795 (third-largest domestic "
          "market; airports handled 412 million passengers in FY25) ; https://x.com/MoCA_GoI/status/2048737647951270220 (UDAN: 665 routes, 95 "
          "airports) ; https://x.com/Pib_MoCA/status/1980620891831836759 (UDAN 1.56 crore passengers, 3.23 lakh flights, Oct 2025) ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2181310 (UDAN launched 21 Oct 2016; first flight Shimla-Delhi 27 Apr 2017, about half the seats at capped fares) ; "
          "https://x.com/MoCA_GoI/status/2043564042846118041 (next phase 2026-2036: 120 new destinations, 4 crore passengers) ; "
          "https://x.com/narendramodi/status/1975939359523426322 (Navi Mumbai Phase 1, 8 Oct 2025) ; https://x.com/narendramodi/status/2037787855079305454 "
          "(Noida International Airport Phase 1, 28 Mar 2026) ; https://x.com/RamMNK/status/1821890783236268307 (Lok Sabha reply, 9 Aug 2024)")
S_GRAVE = ("https://www.businesstoday.in/india/story/flying-into-turbulence-why-11-indian-carriers-crashed-out-in-the-last-decade-571594-2026-12-07 "
           "(11 carriers in a decade; Jet 2019 insolvency by lenders; Go Air voluntary insolvency 2023) ; https://thewire.in/travel/at-least-11-airlines-shut-down-in-a-decade-and-spicejet-could-be-next ; "
           "https://www.magzter.com/nb/stories/newspaper/The-New-Indian-Express/HITS-AND-MISSES-OF-AVIATION-SECTOR-IN-10-YRS (Kingfisher grounded "
           "20 Oct 2012; Jet 17 Apr 2019; Go First 3 May 2023) ; https://businessinsider.in/business/news/go-first-is-not-the-first-airline-to-fly-into-turbulent-times-in-india/slidelist/99952350.cms "
           "(Go First: Pratt & Whitney engine groundings) ; https://www.theweek.in/wire-updates/business/2026/11/30/domestic-air-passenger-traffic-slumps-5-pc-in-october-to-1-33-cr.html "
           "(DGCA Oct 2026: 1.33 crore passengers, -5.22%; IndiGo 66.2%, Air India Group 24.5%, Akasa 6.7%, SpiceJet 1.0%) ; "
           "https://www.businesstoday.in/latest/corporate/story/spicejet-posts-rs697-65-crore-q4-loss-as-west-asia-conflict-and-fuel-costs-hit-operations-571483-2026-12-06 "
           "(industry-wide fuel costs and weaker rupee raise dollar lease costs)")
S_DEC = ("https://x.com/RamMNK/status/1998381042634563903 (9 Dec 2025: IndiGo's internal mismanagement of crew rosters; 10% curtailment; "
         "fare capping) ; https://x.com/RamMNK/status/1997237782813843867 (refunds by 8 PM, 7 Dec 2025; baggage in 48 hours) ; "
         "https://x.com/sansad_tv/status/1997265519624564875 (fare caps on all airlines) ; https://www.businesstoday.in/amp/india/story/indigo-being-held-accountable-ram-mohan-naidu-says-passengers-got-refunds-worth-over-rs750-crore-505753-2025-12-09 "
         "(Lok Sabha 9 Dec 2025: refunds over Rs 750 crore) ; https://eparlib.sansad.in/bitstream/123456789/3017161/1/4509.pdf (minister's statement "
         "on the IndiGo disruption) ; https://x.com/RamMNK/status/1998784519802073236 (Control Room 011-24604283 / 011-24632987, AirSewa) ; "
         "https://www.khaleejtimes.com/business/aviation/spicejet-no-commercial-flights-december-3-2026 (DGCA cut SpiceJet schedule) ; "
         "https://dailypioneer.com/page1/dgca-issues-show-cause-notice-to-crisis-hit-spicejet (show-cause notice; MoCA data 19 Nov: SpiceJet "
         "on time 25% vs over 80% for other major carriers) ; https://x.com/RamMNK/status/1816435445351506403 (Question Hour 25 Jul 2024)")
S_PEOPLE = ("https://openthemagazine.com/business/quick-take-spicejet-reports-1843-crore-loss-as-auditors-flag-survival-risks-7-things-to-know "
            "(FY26 standalone loss Rs 1,842.77 cr vs profit Rs 58.07 cr; deferred dues to employees, vendors, lessors) ; "
            "https://www.newkerala.com/news/a/spicejet-auditors-flag-going-concern-risks-as-airline-905.htm (board approved raising up to "
            "Rs 5,500 crore) ; https://www.newsbytesapp.com/news/business/spicejet-reports-1-842-8cr-loss-in-fy26/story (revenue Rs 4,633 cr vs "
            "Rs 5,284 cr) ; https://www.travelextra.ie/spicejet-faces-operational-and-financial-crisis-as-auditor-resigns/ (auditor Kalyaniwalla & "
            "Mistry disclaimer, resigned effective 5 Dec) ; https://finance.biggo.com/news/5579bb3c-588e-4df5-82c0-54a47825da6c (BSE suspension "
            "10 Dec; appeal to SAT, 'death knell') ; https://newstodaynet.com/2026/12/12/sebi-examines-spicejets-financial-disclosures/ (SEBI "
            "preliminary examination per Reuters; early stage) ; https://english.dainikjagranmpcg.com/business/sebi-probes-spicejet-over-possible-disclosure-violations-and-financial-irregularities/article-50648 "
            "(SpiceJet: no communication from SEBI) ; https://www.deccanherald.com/india/spicejet-crisis-cti-demands-refunds-escrow-account-staff-wage-safeguards-4243502 "
            "(CTI: refunds in 7 days, escrow, wages) ; https://www.businesstoday.in/latest/corporate/story/spicejet-crisis-govt-gives-embattled-airline-time-to-revamp-itself-says-aviation-minister-572043-2026-12-09 (special cell)")
S_NEXT = ("https://www.theweek.in/wire-updates/business/2026/11/30/domestic-air-passenger-traffic-slumps-5-pc-in-october-to-1-33-cr.html (Oct 2026 "
          "shares) ; https://takshashila.org.in/content/blogs/20270723-IndiGo-Market-Concentration.html (IndiGo 66.3% June 2026, 'worsening "
          "concentration') ; https://www.outlookbusiness.com/news/indigo-air-india-group-control-over-90-of-domestic-market-as-passenger-growth-slows-in-h1 "
          "(two groups above 90%) ; https://x.com/RamMNK/status/1907721815461605627 (UDAN Lok Sabha reply 3 Apr 2025) ; "
          "https://www.business-standard.com/companies/news/sebi-probing-spicejet-over-disclosure-lapses-possible-fund-misuse-126121100403_1.html "
          "(paused to 17 Dec) ; https://x.com/MoCA_GoI/status/2028151584916676808 (PACR helplines 011-24604283 / 011-24632987, AirSewa) ; "
          "https://x.com/RamMNK/status/2130610919994806359 (India's first A350-1000, 9 Dec 2026) ; https://x.com/RamMNK/status/2129551433452187880 "
          "(Guwahati hub and spoke, 6 Dec 2026)")

CH = [
 ch("BUSINESS", "New Delhi", "The day the planes stood still", "Act one. The day the planes stood still.",
    "0", "scheduled SpiceJet flights", ["66 flights cut to 20", "Pause till 31 December", "Passenger cell set up"], S_NOW, [
   ("Picture an airline with a full flight schedule, ticket counters at airports across India, and a booking website that still sells seats.", "sj_crew"),
   ("Now picture it flying not a single scheduled flight in a whole day.", FX(type="number", value=0, suffix=" FLIGHTS", label="scheduled SpiceJet flights in one day", sub="it had DGCA approval for 66 a day only weeks earlier", kicker="The day it stopped")),
   ("That is what happened to SpiceJet, once India's second-largest airline.", "sj_kid"),
   ("Its last scheduled flight of that week, from Kolkata to Delhi, landed on a Wednesday evening, and the next day nothing took off.", FX(type="timeline", title="How the schedule collapsed", items=[["Late Nov", "DGCA cuts schedule"], ["30 Nov", "Minister's review"], ["2 Dec", "Last flight lands"], ["3 Dec", "Zero flights"], ["4-5 Dec", "Pause announced"]], active=3)),
   ("The regulator, the DGCA, had already cut its approved schedule from sixty-six flights a day to twenty.", FX(type="versus", title="SpiceJet's approved daily flights", left=["66", "BEFORE"], right=["20", "AFTER DGCA CUT"], note="a cut of about 70 percent • DGCA order")),
   ("At a meeting chaired by Civil Aviation Minister Ram Mohan Naidu, the Ministry told the airline to fly every approved flight without cancellations.", "rv2"),
   ("It could not.", FX(type="title", kicker="The answer", text="It could not")),
   ("The airline then paused all scheduled flights, first until the tenth of December, then until the seventeenth, and now until the thirty-first.", FX(type="timeline", title="The pause", items=[["5 Dec", "Flights paused"], ["10 Dec", "First deadline"], ["17 Dec", "Second deadline"], ["31 Dec", "Latest deadline"]], active=3)),
   ("Only charter flights kept going.", FX(type="title", kicker="Still flying", text="Charter flights only")),
   ("The minister said the government had given SpiceJet the time it asked for.", FX(type="quote", text="Protecting passenger interest is our priority.", name="Ram Mohan Naidu Kinjarapu", role="Union Civil Aviation Minister • 8 December 2026")),
   ("The Ministry set up a special cell for cancellations, refunds and restoring seats on the routes SpiceJet used to fly.", "rv3"),
   ("Two days later he went further.", FX(type="quote", text="Whatever rights are for the passengers, they have to be guarded.", name="Ram Mohan Naidu Kinjarapu", role="Union Civil Aviation Minister • 10 December 2026")),
   ("So how does a twenty-year-old airline, that has cheated death before, end up on the ground?", "sj_fam"),
   ("To answer that, you have to go back to its very first flight.", FX(type="title", kicker="23 May 2005", text="Where it began")),
 ]),
 ch("BUSINESS", "Delhi to Ahmedabad", "The airline that refused to die", "Act two. The airline that refused to die.",
    "2005", "first SpiceJet flight", ["Low fares for all", "Grounded in 2014", "Rescued in 2015"], S_HIST, [
   ("The twenty-third of May, two thousand and five: a red-and-white jet takes off from Delhi for Ahmedabad.", FX(type="title", kicker="23 May 2005", text="SpiceJet's first flight")),
   ("SpiceJet sold seats at prices that, for the first time, made many Indians compare flying with the train.", "sj_kid"),
   ("Its company roots went back to an older airline, ModiLuft, from the nineteen nineties.", FX(type="timeline", title="One company, many lives", items=[["1990s", "ModiLuft"], ["2005", "SpiceJet flies"], ["2010", "New owners"], ["2015", "Founder returns"]], active=1)),
   ("In twenty ten, control passed to a media group, and the airline kept growing.", "sj_crew"),
   ("But by December twenty fourteen, it was in deep trouble.", FX(type="title", kicker="17 December 2014", text="Grounded for fuel")),
   ("Oil companies stopped supplying jet fuel over unpaid dues of about fourteen crore rupees, and every SpiceJet flight was cancelled for a day.", FX(type="number", value=14, prefix="Rs ", suffix=" CRORE", label="unpaid fuel dues that grounded SpiceJet", sub="17 December 2014 • flights resumed the next day", kicker="Twelve years ago")),
   ("In January twenty fifteen, its co-founder Ajay Singh took the airline back, along with its debts.", FX(type="title", kicker="January 2015", text="The founder returns")),
   ("The year it changed hands, SpiceJet had lost six hundred and eighty-seven crore rupees.", FX(type="number", value=687, prefix="Rs ", suffix=" CR", label="SpiceJet's loss in 2014-15", sub="the year before the turnaround", kicker="The low point")),
   ("Fuel prices fell, routes were redrawn, and the next year the airline made a profit of about four hundred and fifty crore rupees.", FX(type="versus", title="SpiceJet's turnaround", left=["-687", "2014-15, RS CR"], right=["+450", "2015-16, RS CR"], note="approximate • company results")),
   ("In twenty nineteen, when Jet Airways collapsed, SpiceJet took over about thirty of the planes Jet had grounded.", FX(type="number", value=30, suffix=" PLANES", label="ex-Jet Airways aircraft taken over", sub="2019", kicker="Seizing the moment")),
   ("But the same year, the worldwide grounding of the Boeing seven-three-seven MAX took thirteen of its own jets out of service.", FX(type="number", value=13, suffix=" JETS", label="SpiceJet 737 MAX grounded worldwide", sub="March 2019", kicker="The blow")),
   ("Then came the pandemic, years of losses, unpaid lessors and court cases.", FX(type="title", kicker="2020 to 2024", text="Losses year after year")),
   ("Its chairman once called it an airline that refuses to die.", FX(type="quote", text="This is an airline that refuses to die.", name="Ajay Singh", role="SpiceJet Chairman and Managing Director • in an interview")),
   ("But all around this struggling airline, something remarkable was happening to India's skies.", "nm1"),
 ]),
 ch("INDIA", "Across India", "The boom", "Act three. The boom.",
    "164", "airports in 2025", ["74 airports in 2014", "Third-largest market", "120 new destinations"], S_BOOM, [
   ("In twenty fourteen, India had seventy-four operational airports.", FX(type="number", value=74, suffix=" AIRPORTS", label="operational airports in India", sub="2014 • Ministry of Civil Aviation", kicker="Then")),
   ("By twenty twenty-five, it had one hundred and sixty-four.", FX(type="versus", title="Operational airports in India", left=["74", "2014"], right=["164", "2025"], note="Ministry of Civil Aviation annual report 2025")),
   ("Prime Minister Narendra Modi opened the first phase of the new Navi Mumbai airport, a second gateway for one of the busiest cities in the world.", "nm2"),
   ("Months later he opened the Noida International Airport at Jewar, to ease the load on Delhi.", "no1"),
   ("India is now the world's third-largest domestic aviation market.", FX(type="title", kicker="World ranking", text="Third-largest domestic market")),
   ("In the year to March twenty twenty-five, Indian airports handled four hundred and twelve million passengers.", FX(type="number", value=412, suffix=" MILLION", label="passengers handled at Indian airports", sub="financial year 2024-25", kicker="Footfall")),
   ("A big part of that came from small towns, through the government's regional scheme, UDAN, short for Ude Desh ka Aam Nagrik.", "ud1"),
   ("Its first flight took off in April twenty seventeen, from Shimla to Delhi, with fares capped for about half the seats.", FX(type="title", kicker="27 April 2017", text="First UDAN flight: Shimla to Delhi")),
   ("UDAN has opened six hundred and sixty-five routes and connected ninety-five airports that had few or no flights.", FX(type="number", value=665, suffix=" ROUTES", label="UDAN routes operationalised", sub="95 unserved and underserved airports connected", kicker="UDAN")),
   ("By last year it had carried more than one and a half crore passengers on over three lakh flights.", FX(type="number", value=1.56, dec=2, suffix=" CRORE", label="passengers flown under UDAN", sub="on 3.23 lakh flights • October 2025", kicker="Ordinary citizens")),
   ("Its next phase aims at one hundred and twenty new destinations and four crore passengers over ten years.", FX(type="versus", title="UDAN's next decade, 2026 to 2036", left=["120", "NEW PLACES"], right=["4 CR", "PASSENGERS"], note="Ministry of Civil Aviation target")),
   ("The Prime Minister launched that next phase at Jodhpur, with a new terminal building.", "jo1"),
   ("New terminals have opened from Halwara in Punjab to Guwahati in Assam.", "hw1"),
   ("In Parliament, the Civil Aviation Minister set out what this growth is supposed to lead to.", ("vayuyan", 5)),
 ]),
 film("Lok Sabha", "From 74 airports to number one", "The Civil Aviation Minister in the Lok Sabha.", "vayuyan", 4.5, 35,
      "This official video shows Civil Aviation Minister Ram Mohan Naidu Kinjarapu speaking in the Lok Sabha on India's aviation growth.",
      S_BOOM, tag="IN THEIR OWN WORDS",
      speaker={"name": "Ram Mohan Naidu Kinjarapu", "role": "Union Civil Aviation Minister • Lok Sabha, August 2024"}),
 ch("BUSINESS", "Across India", "The graveyard of airlines", "Act four. The graveyard of airlines.",
    "11", "airlines shut in a decade", ["Kingfisher 2012", "Jet Airways 2019", "Go First 2023"], S_GRAVE, [
   ("So if more Indians fly every year, why do Indian airlines keep dying?", "no2"),
   ("Kingfisher Airlines was grounded in October twenty twelve.", FX(type="timeline", title="India's fallen airlines", items=[["Oct 2012", "Kingfisher"], ["Apr 2019", "Jet Airways"], ["May 2023", "Go First"], ["Dec 2026", "SpiceJet pauses"]], active=0)),
   ("Jet Airways, once the country's biggest private airline, stopped flying in April twenty nineteen, and its lenders took it to insolvency.", FX(type="title", kicker="17 April 2019", text="Jet Airways stops flying")),
   ("Go First, its planes stuck on the ground with engine problems, filed for insolvency itself in May twenty twenty-three.", FX(type="title", kicker="3 May 2023", text="Go First files for insolvency")),
   ("Counting small regional airlines, at least eleven Indian carriers have shut down in a decade.", FX(type="number", value=11, suffix=" AIRLINES", label="Indian carriers shut in about a decade", sub="including small regional operators", kicker="The toll")),
   ("The reasons repeat.", FX(type="title", kicker="Why airlines fail", text="Fuel • Rupee • Leases")),
   ("Jet fuel is one of an airline's biggest costs, and its price swings with world oil prices.", FX(type="title", kicker="The biggest bill", text="Jet fuel")),
   ("Planes are leased in dollars, so every time the rupee weakens, rent, maintenance and insurance get dearer.", FX(type="title", kicker="Paid in dollars", text="Weak rupee, costly planes")),
   ("Fares, meanwhile, are kept low by fierce competition for price-sensitive travellers.", FX(type="title", kicker="Meanwhile", text="Fierce fare wars")),
   ("And this year, passenger numbers fell.", FX(type="number", value=1.33, dec=2, suffix=" CRORE", label="domestic air passengers in October 2026", sub="down 5.2% from a year earlier • DGCA", kicker="A weak year")),
   ("The strong got stronger: IndiGo's share of domestic flyers rose to sixty-six percent.", FX(type="ring", value=66.2, suffix="%", label="IndiGo's domestic market share", sub="October 2026 • DGCA", kicker="The leader")),
   ("SpiceJet, which had about five percent of the market three years ago, was down to one percent.", FX(type="versus", title="SpiceJet's share of domestic flyers", left=["5%", "OCT 2023"], right=["1%", "OCT 2026"], note="DGCA monthly data")),
   ("But it was not only the weak airlines that could fail passengers, as India learnt exactly a year earlier.", "ig1"),
 ]),
 ch("INDIA", "New Delhi", "Two Decembers", "Act five. Two Decembers.",
    "10%", "IndiGo flights curtailed", ["Fare caps imposed", "Refunds ordered", "Control room set up"], S_DEC, [
   ("December twenty twenty-five: thousands of IndiGo flights are cancelled across India in a few days.", "ig2"),
   ("The minister blamed the airline's own mismanagement of crew rosters, flight schedules and communication.", FX(type="quote", text="Indigo's internal mismanagement of crew rosters, flight schedules and inadequate communication.", name="Ram Mohan Naidu Kinjarapu", role="Union Civil Aviation Minister • 9 December 2025")),
   ("Other airlines pushed fares up, and the Ministry used its powers to cap fares on every affected route.", "farecap"),
   ("IndiGo was ordered to finish refunds by a fixed deadline and deliver lost bags to passengers' homes within forty-eight hours.", FX(type="number", value=48, suffix=" HOURS", label="to deliver separated bags to passengers' homes", sub="refunds ordered by 8 PM, 7 December 2025", kicker="The orders")),
   ("Its chief executive was summoned to the Ministry.", "in1"),
   ("The government cut IndiGo's schedule by ten percent, so that it could fly the rest reliably.", FX(type="ring", value=10, suffix="%", label="of IndiGo's routes curtailed", sub="December 2025 • every destination still served", kicker="The order")),
   ("The minister told the Lok Sabha that passengers had been refunded more than seven hundred and fifty crore rupees.", FX(type="number", value=750, prefix="Rs ", suffix=" CR+", label="refunded to IndiGo passengers", sub="Lok Sabha, 9 December 2025", kicker="Refunds")),
   ("A Ministry control room began taking passengers' complaints round the clock.", "in2"),
   ("In that crisis, SpiceJet itself added extra flights for stranded travellers.", "sj_more"),
   ("A year on, the crisis is different: not a giant tripping, but a small airline running out of cash.", "ig3"),
   ("On some days in November, only about a quarter of SpiceJet's flights ran on time, against more than eighty percent for other big airlines.", FX(type="versus", title="Flights on time, a day in November 2026", left=["25%", "SPICEJET"], right=["80%+", "OTHER MAJORS"], note="Ministry of Civil Aviation data")),
   ("The DGCA issued it a show-cause notice listing repeated breaches of the rules.", FX(type="title", kicker="DGCA", text="Show-cause notice")),
   ("The lesson from both Decembers is the same: when an airline fails, the passenger pays first.", "me1"),
   ("The minister has said what he sees as his first duty to those passengers.", ("qh", 101)),
 ]),
 film("Lok Sabha", "The customer is king", "The Civil Aviation Minister on affordable fares.", "qh", 101, 16,
      "This official video shows Civil Aviation Minister Ram Mohan Naidu Kinjarapu answering a question on air fares in the Lok Sabha.",
      S_DEC, tag="IN THEIR OWN WORDS",
      speaker={"name": "Ram Mohan Naidu Kinjarapu", "role": "Union Civil Aviation Minister • Lok Sabha Question Hour, July 2024"}),
 ch("BUSINESS", "Airports across India", "The people left on the ground", "Act six. The people left on the ground.",
    "Rs 1,843 CR", "SpiceJet's loss in 2025-26", ["Auditor quits", "Trading suspended", "Refunds first, say traders"], S_PEOPLE, [
   ("Behind every grounded plane are people: the family with tickets for a wedding, the student flying home for the holidays.", "sj_fam"),
   ("Pilots, cabin crew and engineers, whose salaries the airline admits it has delayed.", "sj_crew"),
   ("And travel agents, small vendors and leasing companies waiting to be paid.", FX(type="title", kicker="Waiting to be paid", text="Staff • Vendors • Lessors")),
   ("The airline's own accounts tell the story.", FX(type="number", value=1843, prefix="Rs ", suffix=" CR", label="SpiceJet's net loss in 2025-26", sub="standalone • against a profit of Rs 58 crore a year earlier", kicker="The accounts")),
   ("In the year to March, it lost more than eighteen hundred crore rupees, after a small profit the year before.", FX(type="versus", title="SpiceJet, net result", left=["+58", "2024-25, RS CR"], right=["-1,843", "2025-26, RS CR"], note="company filing, 6 December 2026")),
   ("Its revenue from operations fell by more than twelve percent.", FX(type="versus", title="SpiceJet revenue from operations", left=["5,284", "2024-25, RS CR"], right=["4,633", "2025-26, RS CR"], note="down 12.3% • company filing")),
   ("Its auditors refused to give an opinion on the accounts, citing significant doubt that it could continue as a going concern, and then resigned.", FX(type="title", kicker="The auditors", text="No opinion, then resigned")),
   ("The stock exchange suspended trading in its shares, and the airline has appealed against that.", FX(type="title", kicker="Stock exchange", text="Trading suspended")),
   ("News agency reports say the market regulator, SEBI, is examining its disclosures, but SpiceJet says it has received no such notice.", FX(type="title", kicker="Reported", text="Regulator examining accounts")),
   ("SpiceJet's board has approved raising up to five thousand five hundred crore rupees to restore its fleet and pay its dues.", FX(type="number", value=5500, prefix="Rs ", suffix=" CR", label="fundraising approved by SpiceJet's board", sub="to restore the fleet and clear dues", kicker="The rescue plan")),
   ("Not everyone wants to wait for that.", FX(type="title", kicker="The objections", text="Refunds first")),
   ("The traders' body CTI has demanded refunds within seven days, an escrow account for ticket money, and protection for staff wages.", FX(type="quote", text="First refund, salary and agents' money, then talk about flights.", name="Chamber of Trade and Industry (CTI)", role="Statement • December 2026")),
   ("The Ministry's answer is the special cell, and the minister's promise that every ticket sold must be refunded if the passenger wants it.", "rv4"),
   ("But a bigger question hangs over every traveller: if airlines keep falling, who will be left to sell you a ticket?", "no4"),
 ]),
 ch("INDIA", "New Delhi", "What next for your fare", "Act seven. What next for your fare.",
    "90%", "of flyers on two airline groups", ["IndiGo 66%", "Air India Group 24.5%", "UDAN kick-starts routes"], S_NEXT, [
   ("Today, two airline groups carry about nine out of every ten domestic flyers in India.", FX(type="bars", title="Share of domestic flyers, October 2026", rows=[["IndiGo", 66.2, 66.2], ["Air India Group", 24.5, 24.5], ["Akasa Air", 6.7, 6.7], ["SpiceJet", 1.0, 1.0]], legend=False, note="DGCA data • percent of domestic passengers")),
   ("Economists warn that when competition shrinks, fares can rise and passengers have fewer choices when things go wrong.", FX(type="title", kicker="The concern", text="Fewer airlines, fewer choices")),
   ("Akasa Air, barely four years old, has grown to almost seven percent.", FX(type="number", value=6.7, dec=1, suffix="%", label="Akasa Air's domestic market share", sub="October 2026 • DGCA", kicker="The newcomer")),
   ("India's airlines also have hundreds of new aircraft on order, and the first Airbus A three-fifty-one-thousand for Air India has just arrived.", ("a350", 2)),
   ("New hub-and-spoke services let passengers from cities like Guwahati clear immigration at home and change planes in Delhi.", "gw1"),
   ("And the government says its job is to open routes, not to run airlines.", "aa3"),
   ("In the Lok Sabha, the minister explained how UDAN is meant to work.", ("udan", 25)),
 ]),
 film("Lok Sabha", "A kick-start, not a crutch", "The Civil Aviation Minister on the UDAN scheme.", "udan", 24.5, 97,
      "This official video shows Civil Aviation Minister Ram Mohan Naidu Kinjarapu explaining the UDAN scheme in the Lok Sabha.",
      S_NEXT, tag="IN THEIR OWN WORDS",
      speaker={"name": "Ram Mohan Naidu Kinjarapu", "role": "Union Civil Aviation Minister • Lok Sabha Question Hour, April 2025"}),
 ch("INDIA", "New Delhi", "The deadline", "And finally. The deadline.",
    "31 DEC", "SpiceJet's latest restart date", ["Check your flight", "Ask for a refund", "Ministry helpline"], S_NEXT + " ; " + S_NOW, [
   ("For SpiceJet, the next date to watch is the thirty-first of December, when its extended pause is due to end.", FX(type="timeline", title="What to watch", items=[["3 Dec", "Zero flights"], ["10 Dec", "Shares suspended"], ["17 Dec", "Pause extended"], ["31 Dec", "Pause due to end"]], active=3)),
   ("If new money arrives, it may fly a smaller schedule; if not, it could join the list of fallen airlines.", "sj_kid"),
   ("The government has said it wants the airline back in the air, but not at the cost of the people who paid for tickets.", FX(type="quote", text="The government's vision is to ensure that SpiceJet gets back on its feet and resumes operations.", name="Ram Mohan Naidu Kinjarapu", role="Union Civil Aviation Minister • 10 December 2026")),
   ("If you hold a SpiceJet ticket, check your flight status before you leave for the airport.", FX(type="title", kicker="If you hold a ticket", text="Check before you go")),
   ("If your flight is cancelled, you are entitled to a refund or another arrangement under the DGCA's passenger rules.", FX(type="title", kicker="Your right", text="Refund or rebooking")),
   ("If the airline does not respond, you can complain on the AirSewa app or portal, or call the Ministry's helpline on zero one one, two four six zero four two eight three.", FX(type="title", kicker="Ministry helpline", text="011-24604283 • AirSewa")),
   ("Twelve years ago, SpiceJet was grounded for a day over fuel bills and came back.", FX(type="versus", title="SpiceJet grounded", left=["1", "DAY, 2014"], right=["25+", "DAYS, 2026"], note="2014: fuel dues • 2026: cash crunch, pause to 31 December")),
   ("This time, the airports are bigger, the market is bigger, and the stakes are bigger.", "nm3"),
   ("India's skies are not short of passengers; they are short of airlines strong enough to carry them.", "no1"),
   ("Whether SpiceJet takes off again or not, that is the problem India's aviation now has to solve.", "me2"),
 ]),
]

if __name__ == "__main__":
    d = feature(2, "spicejet_grounded", "SpiceJet grounded: inside India's airline crisis", "VNN Special",
                "On one day this month, an airline that was once India's second-largest did not fly a single scheduled flight. Its planes are still on the ground. In this VNN Special: how SpiceJet fell out of the sky, what the government is doing for stranded passengers, and what India's airline crisis means for the fare you pay.",
                CH, MEDIA, youtube={
                    'title': "SpiceJet Crisis Explained: Why the Airline Stopped Flying and What It Means for You | VNN Special",
                    'hook': "ZERO FLIGHTS IN A DAY", 'hook2': 'REFUNDS • FARES • 31 DEC DEADLINE',
                    'first': "SpiceJet crisis explained: why SpiceJet suspended all scheduled flights till 31 December 2026 (extended from 17 December), the DGCA schedule cut from 66 to 20, the Rs 1,843 crore loss, the Civil Aviation Ministry's refund cell, India's fallen airlines and what it means for air fares and passengers.",
                    'tags': ['SpiceJet crisis', 'SpiceJet news', 'SpiceJet flights cancelled', 'SpiceJet refund', 'SpiceJet shutdown', 'Ram Mohan Naidu', 'DGCA', 'Indian aviation crisis', 'IndiGo market share', 'UDAN scheme', 'Jet Airways', 'Go First', 'airfare India', 'AirSewa', 'Civil Aviation Ministry'],
                    'hashtags': ['#SpiceJet', '#IndianAviation', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (14 Dec 2026): The Deshbhakt 'Has India's Aviation Dream Turned Into A Nightmare? | Crisis Deeper Than SpiceJet?' 1.90M/5 d; Think School 'WTF Is Wrong With SpiceJet?' 1.15M/5 d; StudyIQ 'SpiceJet crisis: India's aviation market in trouble?' 526K/5 d; RJ Raunac 'Kyon doob rahi hai SpiceJet?' 354K/4 d; Telangana Eye 324K/3 d; Harsh Solanki 'New Airline in India?' 217K/3 d"})
    d["feature"].update(made="14 Dec 2026", facts_as_of="18 Dec 2026 (scheduled flights paused to 31 Dec – extended on 15 Dec from 17 Dec; BSE suspension 10 Dec; FY26 results 6 Dec; DGCA October 2026 data)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "2_spicejet_grounded.json"), "w"), ensure_ascii=False, indent=1)
