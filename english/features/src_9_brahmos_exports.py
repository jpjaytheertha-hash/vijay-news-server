"""VNN Special 9 (Specials v2 format, Vijay 3 Dec 14:16) – BrahMos and India's defence exports: how India went from one
of the world's biggest arms buyers to selling missiles to the world – the BrahMos story, the Philippines, Lucknow, Vietnam,
Indonesia, the UAE talks, Akash and Pinaka, and what it means for you.
Facts as of 6 Dec 2026 (MoD export figures FY 2025-26 of 2 Apr 2026; defence production FY 2025-26 of 17 Jun 2026; UAE talks
reported 1 Dec 2026, expected to be finalised early 2027).
Trend signal (6 Dec 2026): YouTube search, this week – 'india defence': "How India Went From World's Top Arms Importer to Global
Defence Exporter (BrahMos, Pinaka & Apache)" 89K/6 d, "Indian Defence Updates: … $800M BrahMos Philippines …" 75K/17 h, "UAE to
Manufacture Indian Akash & QRSAM …"; 'brahmos': "UAE को चाहिए भारत की BRAHMOS! $800 Million की डील" 93K/2 d, "Why Does UAE Want
India's BrahMos Missile?" 74K/3 d, "Turkey Takes BrahMos To UN …" 152K/4 d, "How BrahMos Works" 52K/2 d. Family (2) defence power +
(5) India in the world + (1) manufacturing. Not in slots 1–8 (Army, RBI, GST, Census, Labour, Navy, Railways, GDP); flagged on 5 Dec
as the next candidate. X search showed a Cloudflare human check this run – tweet IDs found through web search and news embeds,
media read from the official posts via cdn.syndication.twimg.com and looked at frame by frame."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
MOD_P, MOD_V = "Ministry of Defence (X) • File photo", "Ministry of Defence (X) • File video"
RS_P = "Rajnath Singh (X) • File photo"
MODI_P, MODI_V = "Narendra Modi (X) • File photo", "Narendra Modi (X) • File video"
MEA_P = "MEA India (X) • File photo"
NAVY_P, NAVY_V = "Indian Navy (X) • File photo", "Indian Navy (X) • File video"
WNC_P, WNC_V = "Western Naval Command (X) • File photo", "Western Naval Command (X) • File video"
SC_P, SC_V = "Indian Army Southern Command (X) • File photo", "Indian Army Southern Command (X) • File video"
YOGI_P = "Yogi Adityanath (X) • File photo"
PIB_P = "PIB India (X) • File photo"
MEDIA = {
    # Ministry of Defence film for the BrahMos Lucknow unit, 11 May 2025 (266 s): BrahMos logo 2 s, vertical launch 11 s, Su-30MKI
    # 20 s, 'ultimate weapon of choice' card 29 s, launch 38 s, multi-platform 47 s, '12th June 2001' 65 s, missile in flight 74 s,
    # land/air/sea graphic 92 s, launch 101 s, mobile launchers 110 s, export contract handover (Philippines flags) 137 s, missile
    # model 155 s, production line / technicians 200–218 s, 'BRAHMOS' 227 s, missile display 236–254 s, MoD outro 263 s
    "modf": {"image": V.format("amplify_video/1921441897148542976/vid/avc1/1920x1080/iljFuRQBhISS1QJm.mp4"), "credit": MOD_V},
    # Indian Army (Southern Command) BrahMos combat launch over the Bay of Bengal, 1 Dec 2025 (47 s; intro titles to 9 s, launcher
    # 12–15 s, launch 27–33 s, missile in flight 36–39 s, end titles from 42 s)
    "army": {"image": V.format("amplify_video/1995484634717794304/vid/avc1/640x364/pGY4BbFOpb7K0mkk.mp4"), "credit": SC_V},
    # Indian Army Western Command BrahMos salvo launch, Andaman & Nicobar, 15 Jan 2025 (20 s; launch 3 s, two trails 9–18 s)
    "salvo": {"image": V.format("ext_tw_video/1879493641627955200/pu/vid/avc1/1280x720/B41D3Czub4CBt5HJ.mp4"), "credit": "Indian Army Western Command (X) • File video"},
    # Indian Navy destroyer fires extended-range BrahMos, 24 Jan 2024 (16 s, launch 6–12 s)
    "navy24": {"image": V.format("ext_tw_video/1750156717592047616/pu/vid/avc1/1458x720/24KD4ZpMI_w-oi8D.mp4"), "credit": NAVY_V},
    # INS Imphal maiden BrahMos firing, 22 Nov 2023 (9 s)
    "imphal": {"image": V.format("ext_tw_video/1727180730273562624/pu/vid/avc1/848x480/Nm3wYYnASK1Jpc5M.mp4"), "credit": WNC_V},
    # INS Mormugao maiden BrahMos firing, 14 May 2023 (6 s, fireball 2 s)
    "mormugao": {"image": V.format("ext_tw_video/1657712052083761154/pu/vid/1280x720/8EC58astvcLQaZ-I.mp4"), "credit": NAVY_V},
    # Narendra Modi: highlights of his welcome in Jakarta, 6–7 Jul 2026 (149 s; fighter escort 6–16 s, Prabowo at the airport 36–46 s,
    # cultural welcome 61–66 s, diaspora 71–96 s)
    "modiv": {"image": V.format("amplify_video/2074325060370743296/vid/avc1/1920x1080/Bc0aLTxkvPm_NtpL.mp4"), "credit": MODI_V},
    # DRDO: Akash Prime destroys high-speed targets in Ladakh, 17 Jul 2025 (38 s; launch 0–8 s)
    "akash": {"image": V.format("amplify_video/1945783968768610305/vid/avc1/1280x720/5LQAB1ABFQn6QBKE.mp4"), "credit": "DRDO (X) • File video"},
    # DRDO: Pinaka Long Range Guided Rocket test, Chandipur, 8 Jul 2026 (6 s, square; launcher firing 0–5 s)
    "pinaka": {"image": V.format("amplify_video/2074857584952320001/vid/avc1/2022x2022/0IRzjQSS5cr4EEXI.mp4"), "credit": "DRDO (X) • File video"},
    # cards (text)
    "rs_exp": {"image": X.format("HE3yIgbaAAENSnk"), "credit": RS_P, "textimg": True},             # 'India's Defence Exports at an all-time high' bar chart
    "mod_exp": {"image": X.format("HE4QOMmbcAENC0S"), "credit": MOD_P, "textimg": True},           # 'significant milestone' 23,622 → 38,424, gun
    "kr_exp": {"image": X.format("HLKOpZRakAAG4yC"), "credit": "Kiren Rijiju (X) • File photo", "textimg": True},  # 686 crore → 38,400+ crore
    "pib_capex": {"image": X.format("HK_tspHbkAATeZD"), "credit": PIB_P, "textimg": True},         # defence capital expenditure 94,587 → 2.19 lakh crore
    "pib_budget": {"image": X.format("HK_ttS_bcAAiVx8"), "credit": PIB_P, "textimg": True},        # defence budget 2.53 → 7.85 lakh crore
    "pib_rd": {"image": X.format("HK_tuqAbYAEPKnl"), "credit": PIB_P, "textimg": True},            # defence R&D allocation
    "pib_prod": {"image": X.format("HK_twOrbwAAMwv-"), "credit": PIB_P, "textimg": True},          # production 46,429 → 1,78,000 crore
    "am_indo": {"image": X.format("HDBYAnGaMAI9sMl"), "credit": "Arjun Ram Meghwal (X) • File photo", "textimg": True},  # 'Indonesia inks deal for BrahMos'
    # photos
    "lko1": {"image": X.format("G3iFStUWsAAoMFF"), "credit": YOGI_P},     # Rajnath Singh and Yogi Adityanath at the BrahMos unit, Lucknow, 18 Oct 2025
    "lko2": {"image": X.format("G3iFStVXwAA-YXP"), "credit": YOGI_P},     # with a missile canister
    "lko_flag": {"image": X.format("G3iFStuWQAAeoPL"), "credit": YOGI_P}, # flag-off ceremony, missile truck
    "lko_team": {"image": X.format("G3iFStkWYAAjFxv"), "credit": YOGI_P}, # team photo at the flag-off
    "rs_lko": {"image": "https://www.rajnathsingh.in/wp-content/uploads/2025/10/image003EBJZ.jpg", "credit": "Rajnath Singh (rajnathsingh.in) • File photo"},  # 'From Make-in-India to Make-for-the-World'
    "rs_inaug": {"image": X.format("GqqGea8WoAAa1zw"), "credit": MOD_P},  # Rajnath Singh inaugurates the Lucknow unit virtually, 11 May 2025
    "rs_inaug2": {"image": X.format("GqqGea0XgAACvEV"), "credit": MOD_P},
    "rs_viet": {"image": X.format("HIpuBy5bsAA752W"), "credit": RS_P},   # with Vietnam's Defence Minister Gen. Phan Van Giang, May 2026
    "rs_viet2": {"image": X.format("HIpuBy8bsAA40YS"), "credit": RS_P},  # guard of honour, Hanoi
    "modi_marcos": {"image": X.format("GxqMIVpawAMMRVf"), "credit": "BrahMos Aerospace (X) • Narendra Modi with President Marcos, file photo"},
    "modi_jk1": {"image": X.format("HMmRnidbgAAqiwO"), "credit": MODI_P},  # ceremonial welcome, Istana Merdeka, 7 Jul 2026
    "modi_jk2": {"image": X.format("HMmRoSPa0AAVGZp"), "credit": MODI_P},  # with President Prabowo
    "modi_jk3": {"image": X.format("HMmRpCmaUAAKy2C"), "credit": MODI_P},  # children with flags
    "modi_land": {"image": X.format("HMikdaGacAAVR6V"), "credit": MODI_P}, # Prabowo welcomes the PM at the airport
    "mea_jk": {"image": X.format("HMmR-BFbcAAo5oZ"), "credit": MEA_P},     # embrace
    "mea_jk2": {"image": X.format("HMmR-BBaUAAnnYW"), "credit": MEA_P},    # guard of honour
    "pmo_talks": {"image": "https://www.pmindia.gov.in/wp-content/uploads/2026/07/H20260707212538.jpg", "credit": "PMO India (pmindia.gov.in) • File photo"},  # delegation talks
    "army_p1": {"image": X.format("G7Fis-db0AA-hmH"), "credit": SC_P},   # BrahMos unit with launchers, Dec 2025
    "army_p2": {"image": X.format("G7Fis-nbAAAuvbd"), "credit": SC_P},   # launch from the trees
    "army_p3": {"image": X.format("G7Fis-iaUAAp21p"), "credit": SC_P},   # missile in flight
    "navy_p": {"image": X.format("F91Em7QWQAAyaSo"), "credit": NAVY_P},  # destroyer launch, Bay of Bengal, Nov 2023
    "navy_p2": {"image": X.format("GEnOTa3WUAEsBZC"), "credit": NAVY_P}, # launch from the deck, Jan 2024
    "morm_p": {"image": X.format("FwD0SHiWwAM3lZC"), "credit": WNC_P},   # night-like deck launch, INS Mormugao
    "salvo_p": {"image": X.format("GhVNfxHXcAApd0c"), "credit": "Indian Army Western Command (X) • File photo"},
}

S_EXP = ("Ministry of Defence (X) / PIB 2 Apr 2026 (defence exports FY 2025-26 Rs 38,424 crore, up Rs 14,802 crore or 62.66% from Rs 23,622 "
         "crore; DPSUs Rs 21,071 crore, 54.84%, up 151%; private Rs 17,353 crore, 45.16%, up 14%) ; All India Radio News 2 Apr 2026 (same) ; "
         "All India Radio News 15 Oct 2026 (Rajnath Singh: from Rs 686 crore in 2013-14 to over Rs 38,000 crore; nearly 100 countries) ; "
         "Business Today 18 Aug 2026 (56 times; over 80 countries; target Rs 50,000 crore exports and Rs 3 lakh crore production by 2029) ; "
         "ThePrint 2 Apr 2026 (more than 80 countries; exporters 128 → 145)")
S_PROD = ("All India Radio News 17 Jun 2026 (defence production FY 2025-26 Rs 1.78 lakh crore, +15.6% from Rs 1.54 lakh crore; +110% since "
          "FY 2020-21) ; PIB India (X) 17 Jun 2026 'The Defence Decade' cards (production 46,429 crore 2014-15 → 1,78,000 crore 2025-26; "
          "defence budget Rs 2.53 lakh crore 2013-14 → Rs 7.85 lakh crore 2026-27; capital expenditure 94,587 crore → 2.19 lakh crore) ; "
          "Business Today 17 Jun / 18 Aug 2026 (nearly fourfold since FY14)")
S_BRAH = ("IDSA 'BrahMos: 25 years of the joint venture' (India–Russia agreement 1998, named after the Brahmaputra and the Moskva) ; CSIS "
          "Missile Threat 'BrahMos' (speed about Mach 2.8–3; land, sea and air versions) ; Ministry of Defence (X) 11 May 2025 film (first "
          "launch 12 June 2001) ; The Tribune / Ajay Banerjee (X) 12 Jun 2026 (25 years since the first test on 12 June 2001)")
S_PHIL = ("ThePrint 19 Apr 2024 (first delivery to the Philippine Marine Corps by IAF C-17, USD 375 million deal of 2022, three batteries for "
          "coastal defence) ; Inquirer / The Star Apr 2025 (second batch sent by sea) ; The Week 5 Nov 2026 / IDRW Dec 2026 (Manila seeks about "
          "five more systems, about 60 missiles – reported, not signed)")
S_LKO = ("Ministry of Defence (X) 11 May 2025 (Rs 300 crore BrahMos facility in Lucknow inaugurated virtually by Rajnath Singh on National "
         "Technology Day, UP Defence Industrial Corridor) ; PIB 18 Oct 2025 (first batch flagged off by Rajnath Singh and Yogi Adityanath; "
         "200 acres; about 100 missile systems a year; contracts of about Rs 4,000 crore with two countries in the past month; 'India is now "
         "playing the role of a giver, not just a taker') ; ThePrint / Deccan Chronicle 18 Oct 2025 (same)")
S_SEA = ("The Star / Reuters 31 May 2026 (Defence Secretary Rajesh Kumar Singh at the Shangri-La Dialogue: Vietnam BrahMos deal 'has already "
         "been signed'; Indonesia in final stages) ; Bloomberg (X) 30 May 2026 (same) ; PMO India 7 Jul 2026 (PM's talks with President "
         "Prabowo at Istana Merdeka, defence MoUs) ; Business Today / The Jakarta Post 7 Jul 2026 (Indonesia signs BrahMos deal during the "
         "PM's Jakarta visit, third buyer after the Philippines and Vietnam; Astra air-to-air missile cooperation; PM conferred Indonesia's "
         "highest civilian honour) ; ANI (X) 7 Jul 2026 (PM: 'conferred Indonesia's highest honour')")
S_UAE = ("Modern Diplomacy / Reuters 1 Dec 2026 (UAE in advanced talks for at least five BrahMos systems, about USD 800 million, expected to "
         "be finalised early next year, would be the largest BrahMos deal) ; NST / Aviation A2Z 2 Dec 2026 (same)")
S_LAND = ("Sunday Guardian 2026 (Armenia first foreign customer of Akash, deliveries from 2024; Pinaka contracted; Mauritius received "
          "Barracuda patrol vessel in 2015) ; Militarnyi / Times of Oman 2026 (Armenia inducts Akash and Pinaka) ; ThePrint 2 Apr 2026 "
          "(DPSU exports mainly munitions, fuses, lightweight torpedoes; private firms armoured vehicles, small arms, bulletproof jackets, UAVs)")
S_ARMY = ("Indian Army Southern Command (X) 1 Dec 2025 (BrahMos combat launch across the Bay of Bengal, hit the designated target) ; Organiser "
          "/ Asianet 1–2 Dec 2025 (same) ; Indian Army Western Command (X) 15 Jan 2025 (salvo launch)")

# Specials v2: cold-open hook, 7 acts with curiosity titles (scene/question → hook), 4 official film breaks, ~15–16 min.
CH = [
 ch("DEFENCE", "New Delhi", "Six hundred and eighty-six crore", "Act one. Six hundred and eighty-six crore.",
    "56×", "defence exports in 12 years", ["₹686 cr in 2013-14", "₹38,424 cr in 2025-26", "Up 62.66% in a year"], S_EXP, [
   ("Twelve years ago, India sold weapons worth just six hundred and eighty-six crore rupees to the rest of the world.", "kr_exp"),
   ("For a country of more than a billion people, that was almost nothing.", ("kr_exp", None)),
   ("India was one of the biggest buyers of weapons on the planet, not a seller.", "pib_budget"),
   ("Now look at the latest full year.", "rs_exp"),
   ("In twenty twenty-five, twenty-six, India's defence exports touched thirty-eight thousand four hundred and twenty-four crore rupees.", "mod_exp"),
   ("That is about fifty-six times more, in just twelve years.", ("rs_exp", None)),
   ("Put simply, for every rupee India earned from weapons back then, it now earns more than fifty.", ("kr_exp", 2)),
   ("In just one year, exports jumped by almost sixty-three percent.", ("mod_exp", None)),
   ("Defence Minister Rajnath Singh called it an all-time high, and said India is becoming a global hub for making defence equipment.", "rs_lko"),
   ("So how did a country that used to shop for weapons start selling them?", ("pib_prod", 2)),
   ("Indian guns, shells, radars, boats and missiles now go to more than eighty countries.", "pib_capex"),
   ("And one weapon has become the face of this story.", ("modf", 11)),
   ("It flies at nearly three times the speed of sound.", ("modf", 74)),
   ("Its name is BrahMos.", ("modf", 2)),
 ]),
 film("India", "Official film: the BrahMos story", "The BrahMos story, in this film from the Ministry of Defence.", "modf", 0, 100,
      "This official film from the Ministry of Defence tells the BrahMos story.", S_BRAH),
 ch("DEFENCE", "Chandipur, Odisha", "Two rivers, one missile", "Act two. Two rivers, one missile.",
    "MACH 3", "nearly three times the speed of sound", ["India–Russia venture, 1998", "First test: 12 June 2001", "Land, sea and air"], S_BRAH + " ; " + S_ARMY, [
   ("Where does a name like BrahMos come from?", ("modf", 2)),
   ("It joins two rivers: India's Brahmaputra and Russia's Moskva.", ("modf", 29)),
   ("In nineteen ninety-eight, India and Russia set up a joint company to build a cruise missile together.", ("modf", 92)),
   ("On the twelfth of June, two thousand and one, the first BrahMos roared off a launcher in Odisha.", ("modf", 65)),
   ("Twenty-five years later, it can be fired from warships, from trucks on land, and from Sukhoi fighter jets.", ("modf", 47)),
   ("Watch this Navy destroyer.", "navy24"),
   ("The missile leaves the deck in a ball of fire, climbs, and turns towards a target far over the horizon.", ("navy24", 6)),
   ("Every new Indian destroyer proves itself the same way.", ("imphal", 3)),
   ("INS Imphal scored a bull's eye in her very first BrahMos firing.", ("imphal", 6)),
   ("On land, the Army fires them in salvos, two missiles within seconds.", ("salvo", 3)),
   ("Speed is the secret.", ("salvo", 9)),
   ("A target has very little time to see it coming, and very little time to react.", "army_p3"),
   ("For years, only India's own forces had this weapon.", "salvo_p"),
   ("Then, a country across the sea asked to buy it.", "modi_marcos"),
 ]),
 ch("DEFENCE", "Manila, Philippines", "The first customer", "Act three. The first customer.",
    "$375 MN", "the Philippines deal, 2022", ["First BrahMos export", "Three coastal batteries", "Delivered from April 2024"], S_PHIL, [
   ("Picture a giant Indian Air Force transport plane landing in Manila in April twenty twenty-four.", ("modf", 137)),
   ("Inside were BrahMos missiles for the Philippine Marine Corps.", ("modf", 101)),
   ("The Philippines had signed the deal in twenty twenty-two, worth three hundred and seventy-five million dollars.", ("modf", 140)),
   ("It was the first time India had ever exported the BrahMos.", ("modf", 146)),
   ("For a missile first tested more than twenty years earlier, this was the moment it went global.", ("modf", 150)),
   ("The deal covers three coastal batteries, to guard the islands from the shore.", ("army", 12)),
   ("A second batch followed by sea in twenty twenty-five.", "army_p1"),
   ("In August twenty twenty-five, Prime Minister Narendra Modi and President Ferdinand Marcos raised ties to a strategic partnership.", "modi_marcos"),
   ("Now, reports say Manila wants more: about five more systems, with around sixty missiles.", ("modf", 236)),
   ("Other countries were watching closely.", ("modf", 245)),
   ("Why are countries lining up?", ("army", 30)),
   ("Because they have seen what it can do.", "army_p2"),
   ("Last December, the Indian Army fired a BrahMos across the Bay of Bengal in a full combat launch.", ("army", 27)),
   ("Watch it hit home.", ("army", 33)),
 ]),
 film("Bay of Bengal", "Official film: the Army's BrahMos combat launch", "The Indian Army's BrahMos combat launch over the Bay of Bengal, from the Army's Southern Command.", "army", 9, 38,
      "This official video shows the Indian Army's BrahMos combat launch over the Bay of Bengal.", S_ARMY),
 ch("DEFENCE", "Lucknow, Uttar Pradesh", "Made in Lucknow", "Act four. Made in Lucknow.",
    "100", "missile systems a year from Lucknow", ["Opened 11 May 2025", "200-acre campus", "First batch: October 2025"], S_LKO, [
   ("To sell missiles to the world, you first need a factory that can make them fast.", ("modf", 200)),
   ("On National Technology Day, the eleventh of May twenty twenty-five, Defence Minister Rajnath Singh opened a new BrahMos unit in Lucknow.", "rs_inaug"),
   ("It cost about three hundred crore rupees and sits on two hundred acres in Uttar Pradesh's defence corridor.", "rs_inaug2"),
   ("The plan is to build about one hundred missile systems a year.", ("modf", 209)),
   ("Five months later, the first missiles rolled out.", "lko_flag"),
   ("Rajnath Singh and Chief Minister Yogi Adityanath flagged off the first batch.", "lko1"),
   ("They walked past gleaming canisters, each one carrying a missile.", "lko2"),
   ("A truck carrying the first Lucknow-made missiles drove out to cheers.", ("lko_flag", 2)),
   ("The Defence Minister said BrahMos had signed contracts worth about four thousand crore rupees with two countries in just one month.", "rs_lko"),
   ("Then he said the line that sums up this whole story.", ("rs_lko", None)),
   ("India, he said, is now playing the role of a giver, not just a taker.", "lko_team"),
   ("Engineers, machinists and small suppliers now work on parts that once came from abroad.", ("modf", 218)),
   ("That is how a factory town is born.", ("lko_team", 2)),
   ("And the biggest orders were still to come, from two of India's closest neighbours at sea.", ("modf", 254)),
 ]),
 ch("DEFENCE", "Jakarta, Indonesia", "Three countries, one handshake", "Act five. Three countries, one handshake.",
    "3", "countries signed for BrahMos", ["Philippines, 2022", "Vietnam signed, 2026", "Indonesia: July 2026"], S_SEA + " ; " + S_UAE, [
   ("Singapore, the thirtieth of May, at Asia's biggest defence meeting.", "rs_viet"),
   ("India's Defence Secretary revealed that Vietnam had already signed a BrahMos deal.", "rs_viet2"),
   ("Vietnam became the second buyer, just weeks after India's Defence Minister met his Vietnamese counterpart.", ("rs_viet", None)),
   ("Five weeks later, Prime Minister Narendra Modi landed in Jakarta.", ("modiv", 31)),
   ("President Prabowo Subianto came to the airport to welcome him in person.", "modi_land"),
   ("The next morning, at the presidential palace, there was a grand ceremonial welcome.", "modi_jk1"),
   ("After the talks, Indonesia signed up for BrahMos, and for India's Astra air-to-air missile too.", "pmo_talks"),
   ("Indonesia became the third country to buy the BrahMos.", "am_indo"),
   ("President Prabowo also gave Prime Minister Modi Indonesia's highest civilian honour.", "modi_jk2"),
   ("And the list may grow.", "mea_jk"),
   ("This week, reports said the United Arab Emirates is in advanced talks to buy at least five BrahMos systems, worth about eight hundred million dollars.", ("modf", 236)),
   ("If it is signed, it would be the biggest BrahMos deal yet.", ("modf", 245)),
   ("Here is how the Prime Minister was welcomed in Jakarta, with fighter jets for an escort.", ("modiv", 11)),
 ]),
 film("Jakarta, Indonesia", "Official film: the Prime Minister's welcome in Jakarta", "Prime Minister Narendra Modi's welcome in Jakarta, in this video shared by the Prime Minister.", "modiv", 0, 75,
      "This official video shows Prime Minister Narendra Modi's welcome in Jakarta, Indonesia.", S_SEA),
 ch("DEFENCE", "India", "Beyond BrahMos", "Act six. Beyond BrahMos.",
    "₹1.78 L CR", "defence production, 2025-26", ["Nearly 4× since 2014-15", "Private firms: 45% of exports", "80+ countries buy"], S_PROD + " ; " + S_LAND + " ; " + S_EXP, [
   ("BrahMos makes the headlines, but it is only one part of the story.", ("modf", 155)),
   ("Armenia became the first foreign buyer of India's Akash air defence missile, with deliveries starting in twenty twenty-four.", ("akash", 0)),
   ("Akash is built to knock enemy drones and jets out of the sky.", ("akash", 4)),
   ("Armenia has also bought India's Pinaka rocket launchers.", ("pinaka", 0)),
   ("Public sector companies sell shells, fuses and lightweight torpedoes.", "mod_exp"),
   ("Private firms sell armoured vehicles, rifles, bulletproof jackets and drones.", ("rs_exp", None)),
   ("Last year, private companies earned forty-five out of every hundred rupees of defence exports.", ("kr_exp", None)),
   ("Last year, the number of Indian companies exporting defence goods rose from one hundred and twenty-eight to one hundred and forty-five.", ("mod_exp", 2)),
   ("The factories behind all this are growing fast.", "pib_prod"),
   ("India's defence production touched one lakh seventy-eight thousand crore rupees, nearly four times the level of twenty fourteen, fifteen.", ("pib_prod", None)),
   ("The defence budget has grown from two lakh fifty-three thousand crore to seven lakh eighty-five thousand crore rupees.", "pib_budget"),
   ("And the money for new equipment has more than doubled.", "pib_capex"),
   ("More of that money is now spent in India, on Indian designs.", "pib_rd"),
   ("Step inside the BrahMos workshop.", ("modf", 196)),
 ]),
 film("Hyderabad and Lucknow", "Official film: inside India's missile workshop", "Inside the BrahMos workshop, in this film from the Ministry of Defence.", "modf", 196, 66,
      "This official film from the Ministry of Defence shows how BrahMos missiles are built in India.", S_LKO),
 ch("DEFENCE", "India", "What it means for you, and what to watch", "Act seven. What it means for you, and what to watch.",
    "₹50,000 CR", "export target by 2029-30", ["UAE deal: early 2027?", "Philippines wants more", "Still a big importer"], S_EXP + " ; " + S_UAE + " ; " + S_PROD, [
   ("So why should a family in Patna or Pune care about missile exports?", ("modf", 227)),
   ("Every rupee earned abroad pays salaries in Indian factories.", ("modf", 209)),
   ("It keeps engineers, welders and small suppliers busy in places like Lucknow, Hyderabad and Bengaluru.", "lko_team"),
   ("Export orders also make each missile cheaper for India's own forces, because the factory makes more of them.", ("modf", 200)),
   ("And countries that buy Indian weapons become partners that stand with India.", "mea_jk2"),
   ("There is still work to do.", "pib_budget"),
   ("India still buys many big weapons from abroad, and the government's target is fifty thousand crore rupees of exports by the end of the decade.", "rs_exp"),
   ("Watch two things.", "navy_p"),
   ("First, the deal with the United Arab Emirates, expected early next year.", ("modf", 245)),
   ("Second, the Philippines, which wants more batteries.", "army_p1"),
   ("Twelve years ago, six hundred and eighty-six crore.", "kr_exp"),
   ("Today, thirty-eight thousand crore, and missiles made in Lucknow guarding coasts across Asia.", "navy_p2"),
   ("India is no longer only buying security.", ("mormugao", 2)),
   ("It is building it, and selling it to the world.", ("navy24", 9)),
 ]),
]

if __name__ == "__main__":
    d = feature(9, "brahmos_exports", "The world wants BrahMos: how India became a missile exporter", "VNN Special",
            "Twelve years ago, India sold weapons worth just six hundred and eighty-six crore rupees to the world. Last year, it sold fifty-six times more, and one missile is leading the charge. In this VNN Special: the BrahMos story, the countries lining up to buy it, and what India's defence boom means for you.",
            CH, MEDIA, youtube={
                'title': "BrahMos Explained: How India Went From Arms Buyer to Missile Exporter | VNN Special",
                'hook': 'THE WORLD WANTS BRAHMOS', 'hook2': '₹686 CR → ₹38,424 CR',
                'first': "India's defence exports hit a record ₹38,424 crore in 2025-26 – 56 times the ₹686 crore of 2013-14. The BrahMos story explained: the Philippines, Vietnam and Indonesia deals, the UAE talks, the Lucknow factory, Akash and Pinaka, and what India's defence export boom means for you.",
                'tags': ['BrahMos', 'BrahMos missile', 'BrahMos export', 'BrahMos UAE deal', 'BrahMos Philippines', 'BrahMos Indonesia', 'BrahMos Vietnam', 'India defence exports', 'India defence exports 2026', 'defence exports 38424 crore', 'BrahMos Lucknow', 'Make in India defence', 'Aatmanirbhar Bharat defence', 'Rajnath Singh', 'PM Modi Indonesia'],
                'hashtags': ['#BrahMos', '#DefenceExports', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'Defence',
                'trend_signal': "YouTube search this week: 'india defence' – 'How India Went From World's Top Arms Importer to Global Defence Exporter (BrahMos, Pinaka & Apache)' 89K/6 d; 'brahmos' – UAE $800 million BrahMos deal videos 74K–93K/2–3 d, 'Turkey Takes BrahMos To UN' 152K/4 d, 'How BrahMos Works' 52K/2 d"})
    d["feature"].update(made="6 Dec 2026", facts_as_of="6 Dec 2026 (MoD exports FY 2025-26; production FY 2025-26; UAE BrahMos talks reported 1 Dec 2026, expected early 2027)")
    json.dump(d, open(__file__.replace("src_9_brahmos_exports.py", "9_brahmos_exports.json"), "w"), ensure_ascii=False, indent=1)
