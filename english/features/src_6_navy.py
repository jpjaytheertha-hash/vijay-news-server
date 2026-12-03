"""VNN Special 6 – Navy Day 2026: how India built a Navy that guards its oil, its trade and its people. Facts as of 3 Dec 2026
(Navy Chief Admiral Krishna Swaminathan's Navy Day press conference, New Delhi, 2 Dec 2026; Navy Day is 4 Dec).
Trend signal (3 Dec 2026): YouTube search 'indian navy' (this week) – Navy Chief's pre-Navy Day Q&A, '20 warships to Hormuz'
explainer, Rafale Marine, third aircraft carrier, 230-ship/500-aircraft plan; Navy Day tomorrow; X India trends on national days."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
NAVY_P, NAVY_V = "Indian Navy (X) • File photo", "Indian Navy (X) • File video"
MODI_P, MODI_V = "Narendra Modi (X) • File photo", "Narendra Modi (X) • File video"
MEDIA = {
    # Indian Navy (X) videos
    "theme": {"image": V.format("amplify_video/2126904749597548544/vid/avc1/2560x1440/Wic8TmyaSHkjEeaB.mp4"), "credit": "Indian Navy Media (X) • File video"},     # 29 Nov 2026 Navy Day theme film 'Surakshit Sagar, Samriddh Bharat' 46 s
    "opdemo": {"image": V.format("amplify_video/2126981578836590592/vid/avc1/1920x1080/fGIyrpfvw6-9dRp9.mp4"), "credit": "Southern Naval Command (X) • File video"},    # 29 Nov 2026 #OpDemo2026 Southern Naval Command 49 s
    "gateway": {"image": V.format("amplify_video/2126888627489959936/vid/avc1/1280x720/f72eYfPYO2Oa8Wv6.mp4"), "credit": "Western Naval Command (X) • File video"},    # 29 Nov 2026 Gateway of India op demo & Beating Retreat 60 s
    "cns": {"image": V.format("amplify_video/2121586070601252864/vid/avc1/1920x1080/1gxYpXwW4_mZimlq.mp4"), "credit": NAVY_V},       # 14 Nov 2026 Adm Krishna Swaminathan reviews POP
    "ina": {"image": V.format("amplify_video/2126677333948129281/vid/avc1/1920x1080/2biATDtMCJf2QVZt.mp4"), "credit": NAVY_V},       # 28 Nov 2026 INA POP, 427 trainees
    "president": {"image": V.format("amplify_video/2126644965254270976/vid/avc1/1920x1080/cBlTDHMHiGRJF7Wn.mp4"), "credit": "President of India (X) • File video"}, # 28 Nov 2026 President inspects INA POP
    "chilka": {"image": V.format("amplify_video/2119753910625947648/vid/avc1/1920x1080/8eEM-57lGSc-Lmz3.mp4"), "credit": NAVY_V},    # 9 Nov 2026 Agniveers INS Chilka
    "indig": {"image": V.format("amplify_video/2126546191496482816/vid/avc1/1920x1080/itzNSk9yC38cQbvV.mp4"), "credit": "President of India (X) • File video"},     # 28 Nov 2026 President at INA: indigenous defence capability
    "ocean": {"image": V.format("amplify_video/2120896671337095169/vid/avc1/1920x1080/UaZn9NEPNzEFVtK7.mp4"), "credit": NAVY_V},     # 12 Nov 2026 'The Indian Navy Across the Oceans' 278 s
    "malabar": {"image": V.format("amplify_video/2121200551405010945/vid/avc1/910x480/Zs8dJQKEaP2A3p0K.mp4"), "credit": NAVY_V},     # 13 Nov 2026 MALABAR 2026, INS Sahyadri
    "rafale_v": {"image": V.format("amplify_video/2116110497858883584/vid/avc1/1920x1080/OIUuc1y7q-kidtpy.mp4"), "credit": NAVY_V},  # 29 Oct 2026 Rafale M first landing on INS Vikrant
    "samarthak": {"image": V.format("amplify_video/2109995067947761664/vid/avc1/3840x2160/D12hQoS773rM3TUS.mp4"), "credit": NAVY_V}, # Oct 2026 first Multi-Purpose Vessel crest
    "mangrol": {"image": V.format("amplify_video/2108558095102476289/vid/avc1/1920x1080/PoU11HhzyUDlfZwx.mp4"), "credit": NAVY_V},   # Oct 2026 ASW craft Mangrol crest
    "ngopv_v": {"image": V.format("amplify_video/2087178924665241600/vid/avc1/1920x1080/f8w6pT71GqbOtCvT.mp4"), "credit": NAVY_V},   # Aug 2026 NGOPV Yard 3037 launch, GRSE
    "mahe": {"image": V.format("amplify_video/2075778714345037824/vid/avc1/1920x1080/S3MZsytKCA6wSv6C.mp4"), "credit": NAVY_V},      # Jul 2026 Mahendragiri (6th P17A) journey 180 s
    "tri": {"image": V.format("amplify_video/2068184451478335488/vid/avc1/1920x1080/GFmpPlJ2TBQ08Flh.mp4"), "credit": NAVY_V},       # Jun 2026 tri-commissioning
    "anjadip": {"image": V.format("ext_tw_video/2027614973200109569/pu/vid/avc1/848x478/j47DNIdfkhQOve-z.mp4"), "credit": NAVY_V},   # 27 Feb 2026 INS Anjadip commissioned, Chennai
    "redsea": {"image": V.format("ext_tw_video/1771522220302401536/pu/vid/avc1/1280x720/mUCHtkqAH3jqBWSb.mp4"), "credit": NAVY_V},   # 23 Mar 2024 Red Sea / anti-piracy response film 125 s
    "ruen_v": {"image": V.format("ext_tw_video/1769349710509191168/pu/vid/avc1/1066x720/8JIacy8LZ3ASsDel.mp4"), "credit": NAVY_V},   # 17 Mar 2024 Ruen operation
    "ruen_v2": {"image": V.format("ext_tw_video/1768845436708691968/pu/vid/avc1/848x480/vhGaYHvSfaDzchiC.mp4"), "credit": NAVY_V},
    "tarini_v": {"image": V.format("ext_tw_video/1887418687688478720/pu/vid/avc1/1920x1080/fNLyeRJzVztDxp7S.mp4"), "credit": NAVY_V}, # Feb 2025 CNS talks to Tarini crew
    "tarini_eq": {"image": V.format("ext_tw_video/1835220248615964672/pu/vid/avc1/1280x720/ji_pmSq7VNftUj4W.mp4"), "credit": NAVY_V},
    # Indian Navy (X) photos
    "rafale1": {"image": X.format("HV3vXe1bYAAHzNG"), "credit": NAVY_P},     # Rafale M landing on Vikrant
    "rafale2": {"image": X.format("HV3vb9zaEAA5aYw"), "credit": NAVY_P},
    "malabar_p": {"image": X.format("HXAFF9tbUAAl6e8"), "credit": NAVY_P},
    "ngopv_gsl": {"image": X.format("HVphAW-agAAInT5"), "credit": NAVY_P},   # Yard 1283 launch, Goa Shipyard, 27 Oct 2026
    "ngopv_grse": {"image": X.format("HURtQqOa4AAdzvQ"), "credit": NAVY_P},  # Yard 3040 launch, GRSE, 10 Oct 2026
    "ngopv_first": {"image": X.format("HEvoCDBbcAAXKXu"), "credit": NAVY_P}, # first NGOPV launch, GSL, 31 Mar 2026
    "inas335": {"image": X.format("G8YWh0ubkAAmDdh"), "credit": NAVY_P},     # INAS 335 MH-60R, 17 Dec 2025
    "dsc": {"image": X.format("G8SwBORa4AMkO0R"), "credit": NAVY_P},         # commissioning salute, Kochi
    "ruen": {"image": X.format("GIwzja6WYAABp65"), "credit": NAVY_P},        # ex-MV Ruen, Mar 2024
    "fire": {"image": X.format("Gu1P-rQXsAAejGE"), "credit": NAVY_P},        # MT Yi Cheng 6 firefighting, 29 Jun 2025
    "escort": {"image": X.format("HMOH79XaQAA0qS1"), "credit": NAVY_P},      # warship beside merchant ship (MV Golden Arsenal, Jul 2026)
    "trikand": {"image": X.format("HLKQdcVa0AAQAMA"), "credit": NAVY_P},     # INS Trikand, Jun 2026
    "tarini_call": {"image": X.format("GjF1ywcbQAAdKOT"), "credit": NAVY_P},
    "tarini_crew": {"image": X.format("GXgDJdBa0AAscIP"), "credit": NAVY_P}, # Lt Cdr Dilna K and Lt Cdr Roopa A
    "mangrol_p": {"image": X.format("HUMay0obYAEyC3D"), "credit": NAVY_P},
    # Narendra Modi (X) / PMO India (X)
    "modi_deck": {"image": X.format("G3r8QeFXkAAV-A6"), "credit": MODI_P},   # 20 Oct 2025 on INS Vikrant flight deck with MiG-29s
    "modi_walk": {"image": X.format("G3r_IRsW4AEQdtN"), "credit": MODI_P},
    "modi_jets": {"image": X.format("G3r8Rr4WgAAqR3D"), "credit": MODI_P},
    "modi_wave": {"image": X.format("G3sxXX3WUAAUGVB"), "credit": MODI_P},   # steampast
    "steampast": {"image": X.format("G3sxYvXXEAA1SEz"), "credit": MODI_P},
    "modi_vik22": {"image": V.format("amplify_video/1565722147766431744/vid/1280x720/H8ikKxB1rcZI0ZGc.mp4?tag=14"), "credit": MODI_V},   # 2 Sep 2022 commissioning
    "vik_special": {"image": V.format("amplify_video/1565577723480707073/vid/1280x720/Z3Zui1xBSnz9D4PD.mp4?tag=14"), "credit": MODI_V},  # 'INS Vikrant is special'
    "modi_vik25": {"image": V.format("amplify_video/1980160894744080384/vid/avc1/1920x1080/aNKuFKzNUld-2qU2.mp4"), "credit": MODI_V},    # 20 Oct 2025 highlights 125 s
    "modi_navyday": {"image": V.format("amplify_video/1996406542825107458/vid/avc1/1920x1080/mfTGoEM9VGN5_rI1.mp4"), "credit": MODI_V},  # Navy Day 2025 greetings 122 s
    "modi_airdemo": {"image": V.format("amplify_video/1980168487147352064/vid/avc1/1920x1080/Zk2AQUJhkJGYyk0d.mp4"), "credit": MODI_V},
    "pmo_three": {"image": X.format("GhUAiLiW0AAq9KR"), "credit": "PMO India (X) • File photo"},   # 15 Jan 2025 three combatants
}

S_PC = "Navy Chief Adm Krishna Swaminathan, Navy Day press conference New Delhi 2 Dec 2026 – DD India 2 Dec 2026 ; Open magazine 2 Dec 2026 ; Business Standard 2 Dec 2026 ; India Defence Wire 2 Dec 2026"
S_URJA = "DD India 2 Dec 2026 (20 warships western Arabian Sea, Op Urja Suraksha since March 2026, 33 vessels through Hormuz, over Rs 16,000 crore) ; Open magazine 2 Dec 2026 ; The Hans India 2 Dec 2026"
S_RED = "DD India 2 Dec 2026 (49+ warships, 492 vessels, 213 lakh tonnes; Gulf of Aden 169 warships, ~3,900 vessels; FV Azini 2 Nov 2026) ; Business Standard 2 Dec 2026 ; Open magazine 2 Dec 2026"
S_RUEN = "Indian Navy (X) 16-17 Mar 2024 (ex-MV Ruen, INS Kolkata, 35 pirates surrendered, 17 crew rescued) ; PIB / Ministry of Defence 17 Mar 2024"
S_VIK = "PIB 2 Sep 2022 (INS Vikrant commissioned by PM at Kochi, built by Cochin Shipyard, new naval ensign) ; Narendra Modi (X) 2 Sep 2022, 20 Oct 2025 (Diwali on INS Vikrant, largest warship built in India) ; ThePrint 2 Dec 2026 (two carriers)"
S_AIR = "India Defence Wire 2 Dec 2026 (Rafale M IGA 28 Apr 2025, 26 jets, deliveries by 2030; MH-60R 24 ordered 2020; INAS 334 Mar 2024, INAS 335 Dec 2025) ; Indian Navy (X) 30 Oct 2026 (first Rafale M landing on Vikrant 29 Oct) ; PIB 28 Apr 2025 ; ThePrint 2 Dec 2026 (third carrier)"
S_BUILD = "DD India 2 Dec 2026 (11 commissioned, 46 under construction, 154 ships, 269 aircraft, 230/500 plan, self-reliant by 2047) ; Open magazine 2 Dec 2026 ; India Defence Wire 2 Dec 2026 ; Indian Navy (X) NGOPV launches 31 Mar, 11 Aug, 10 Oct, 27 Oct 2026"
S_PM3 = "PMO India (X) 15 Jan 2025 ; PIB 15 Jan 2025 (INS Surat, Nilgiri, Vaghsheer commissioned in Mumbai) ; PMO India (X) 27 Aug 2025 (Udaygiri and Himgiri)"
S_HELP = "Indian Navy (X) 2 Jul 2025 (MT Yi Cheng 6 firefighting, North Arabian Sea, 29 Jun 2025) ; Indian Navy (X) 19 Jun 2026 (INS Trikand, MV Fareeda 5) ; PIB / MEA Mar 2025 (MAHASAGAR, PM in Mauritius) ; Indian Navy (X) 13 Nov 2026 (MALABAR 2026)"
S_WOMEN = "DD India 2 Dec 2026 (77 women officers on warships, one in command; 2,384 women Agniveers; all branches open except submarines) ; Open magazine 2 Dec 2026 ; Indian Navy (X) Navika Sagar Parikrama II 2024-25 ; PIB 29 May 2025 (INSV Tarini returns to Goa)"
S_PEOPLE = "DD India 2 Dec 2026 (3,358 trainees passed out at INS Chilka, largest Agniveer batch) ; Indian Navy (X) 28 Nov 2026 (President reviews INA Passing Out Parade, 427 trainees) ; Open magazine 2 Dec 2026"
S_1971 = "Indian Navy official history – Operation Trident, 4 Dec 1971 ; PIB Navy Day releases (Navy Day commemorates Operation Trident)"
S_SEA = "Ministry of Ports, Shipping and Waterways (about 95% of India's trade by volume, about 70% by value moves by sea) ; PIB Maritime India releases"
S_SINDOOR = "Ministry of Defence / DGMO joint briefing 11 May 2025 (Vice Adm A N Pramod: carrier battle group forward deployed, Pakistan's naval units kept in defensive posture near harbours) ; PIB 11 May 2025"

CH = [
 ch("NAVY", "Arabian Sea", "Twenty warships guarding India's oil", "Right now, twenty Indian warships are standing guard in the Arabian Sea. Here is why.",
    "20", "warships in the western Arabian Sea", ["Operation Urja Suraksha since March 2026", "33 ships brought through Hormuz", "Cargo and oil worth over ₹16,000 crore"], S_URJA + " ; " + S_PC, [
   ("As conflict continues in West Asia, twenty Indian warships are standing guard in the western Arabian Sea.", "escort"),
   ("Their job is simple to say and hard to do: keep the oil and cooking gas that India needs moving safely to our ports.", "q:oil tanker ship at sea|tanker,ship"),
   ("Since the conflict began, the Navy has helped thirty-three ships pass safely through the Strait of Hormuz.", ("ocean", 30)),
   ("Together, they carried cargo and oil worth more than sixteen thousand crore rupees.", "q:lpg gas tanker ship port|lpg,tanker"),
   ("That is fuel for our vehicles, gas for our kitchens and raw material for our factories.", "q:indian woman cooking gas stove kitchen|kitchen,gas"),
   ("The Navy Chief, Admiral Krishna Swaminathan, shared these numbers in New Delhi on the second of December, ahead of Navy Day.", "cns"),
   ("Navy Day falls on the fourth of December, and this year its theme is Surakshit Sagar, Samriddh Bharat, which means safe seas, prosperous India.", ("theme", 2)),
   ("In this VNN Special, we tell the story of how India built a Navy that guards its trade, builds its own warships, and reaches out to friends across the oceans.", ("theme", 30)),
 ]),
 film("Indian Ocean", "Official film: Surakshit Sagar, Samriddh Bharat", "First, the Indian Navy's own film for Navy Day twenty twenty-six.", "theme", 0, 46,
      "This official Navy Day film carries the theme safe seas, prosperous India.", "Indian Navy (X) 29 Nov 2026 ; DD India 2 Dec 2026 (Navy Day 2026 theme)"),
 ch("NAVY", "Karachi, 1971", "Why the fourth of December?", "Why do we celebrate Navy Day on the fourth of December? The answer goes back to nineteen seventy-one.",
    "1971", "Operation Trident", ["Missile boats struck Karachi harbour", "Night of 4 December 1971", "A turning point at sea"], S_1971, [
   ("In December nineteen seventy-one, India and Pakistan were at war.", "q:old warship black and white sea|warship,sea"),
   ("On the night of the fourth of December, small Indian missile boats sailed towards Karachi, Pakistan's main port.", "q:naval missile boat night sea|boat,night"),
   ("The operation was called Operation Trident.", "q:navy ship missile launch sea|missile,ship"),
   ("The boats fired their missiles, sank Pakistani ships and set fuel tanks in Karachi harbour on fire, without losing a single Indian sailor.", ("theme", 20)),
   ("It was a daring strike that changed the course of the war at sea, and it showed what a bold, well-planned Navy could do.", "q:sea waves dark night ocean|night,ocean"),
   ("The missile boats were new to the Navy, and their crews had trained hard for exactly such a night.", "q:navy sailors on deck ship|sailors,deck"),
   ("Every year since, the fourth of December has been celebrated as Navy Day, to honour that courage and the sailors who serve today.", "modi_navyday"),
   ("Prime Minister Narendra Modi greets the Navy on this day every year, calling it synonymous with courage and determination.", ("modi_navyday", 30)),
 ]),
 ch("NAVY", "India", "Why the sea matters to every Indian", "But why should a family in a village far from the coast care about the Navy? Because the sea feeds our economy.",
    "95%", "of India's trade by volume moves by sea", ["About 70% by value", "Most oil and gas comes by ship", "Ports, fishing, jobs on the coast"], S_SEA + " ; " + S_URJA, [
   ("About ninety-five percent of India's trade by volume, and about seventy percent by value, moves by sea.", "q:container ship port cranes india|container,port"),
   ("Most of the crude oil and gas that India imports also arrives on ships.", "q:oil tanker port terminal|tanker,terminal"),
   ("The phone in your hand, the fertiliser in the farmer's field and the medicine in your cupboard may all have crossed an ocean.", "q:shipping containers stacked port|containers,port"),
   ("If a sea route is blocked, prices can rise and factories can slow down far away from the sea.", "q:busy indian market shoppers|market,shoppers"),
   ("India also has a long coastline, more than a thousand islands, and lakhs of fishing families who depend on the sea.", "q:indian fishermen boats coast|fishermen,boats"),
   ("India's ports are getting bigger and busier, and more Indian ships are being built to carry our own trade.", "q:indian port cranes container ship|port,cranes"),
   ("So the Navy's work far out at sea protects jobs and prices at home.", ("ocean", 60)),
   ("That is why this year's Navy Day theme links safe seas to a prosperous India.", ("theme", 10)),
 ]),
 ch("NAVY", "Strait of Hormuz", "Operation Urja Suraksha: the energy shield", "Now, the story behind those twenty warships: Operation Urja Suraksha, which means energy security.",
    "33", "ships helped through Hormuz", ["Launched March 2026", "Crude oil, LPG and LNG carriers", "Indian-bound ships guided to safety"], S_URJA, [
   ("When the West Asia conflict flared up in early twenty twenty-six, many ships carrying fuel for India were stuck near the Strait of Hormuz.", "q:strait of hormuz ships aerial|ships,sea"),
   ("This narrow sea passage is the gateway for a large share of the oil and gas India buys from the Gulf.", "q:oil tanker sailing ocean aerial|tanker,ocean"),
   ("In March twenty twenty-six, the Navy launched Operation Urja Suraksha.", ("ocean", 90)),
   ("Indian warships guided ships carrying crude oil, liquefied petroleum gas and liquefied natural gas that were heading for India.", "escort"),
   ("They met these ships at sea and stayed close to them on their way home.", "q:warship escorting cargo ship|warship,ship"),
   ("Thirty-three such ships have come through so far.", "q:lpg carrier ship sea|carrier,ship"),
   ("The Navy Chief said the Navy is ready twenty-four hours a day, seven days a week, to keep the seas safe.", "cns"),
   ("For ordinary families, it helped cooking gas and fuel keep coming in, even with a conflict in the region.", "q:indian family kitchen cooking|family,kitchen"),
 ]),
 ch("NAVY", "Red Sea & Gulf of Aden", "Guarding the world's busiest sea lanes", "The Hormuz mission is not the first time the Navy has stood between trade and danger.",
    "492", "merchant ships kept safe in the Red Sea", ["49+ warships deployed since Oct 2023", "About 213 lakh tonnes of cargo and oil", "Anti-piracy patrols since 2008"], S_RED, [
   ("When attacks on ships began in the Red Sea in October twenty twenty-three, the Indian Navy moved in.", ("redsea", 5)),
   ("Since then, more than forty-nine Indian warships have been deployed in the region.", ("redsea", 30)),
   ("They have helped four hundred and ninety-two merchant ships pass safely, carrying about two hundred and thirteen lakh tonnes of cargo and oil.", "q:cargo ship red sea|cargo,ship"),
   ("Further south, in the Gulf of Aden, the Navy has kept up anti-piracy patrols without a break since two thousand and eight.", "q:navy patrol ship ocean|patrol,ship"),
   ("One hundred and sixty-nine Indian warships have taken part, escorting nearly three thousand nine hundred merchant ships.", "trikand"),
   ("Just last month, on the second of November, a forward-deployed Indian warship helped secure the release of a hijacked fishing vessel named Azini.", "q:fishing vessel sea|fishing,vessel"),
   ("Over the past year, about one hundred Indian naval ships went out on mission-based deployments across the Indian Ocean.", ("ocean", 120)),
   ("India is now seen as a first responder in its own waters.", "malabar_p"),
 ]),
 ch("NAVY", "Arabian Sea", "The Ruen rescue: forty hours that stunned pirates", "One rescue shows what this Navy can do. It is the story of the ship Ruen.",
    "35", "pirates surrendered", ["Ship hijacked by Somali pirates", "INS Kolkata led the operation", "17 crew members freed"], S_RUEN, [
   ("In twenty twenty-three, Somali pirates hijacked a cargo ship called Ruen and later tried to use it to attack other ships.", "ruen"),
   ("In March twenty twenty-four, the Indian Navy intercepted it about two thousand six hundred kilometres from India's coast.", "ruen_v2"),
   ("The destroyer INS Kolkata, built in India, led the operation, supported by other ships, drones and aircraft.", ("ruen_v", 2)),
   ("Marine commandos were dropped into the sea from an Air Force transport plane far from land.", ("redsea", 42)),
   ("After about forty hours of pressure, all thirty-five pirates surrendered.", ("redsea", 98)),
   ("Seventeen crew members were rescued unharmed.", "ruen_v"),
 ]),
 film("Arabian Sea", "Official film: the Navy against piracy", "Here is the Indian Navy's own film on its operations against piracy and attacks at sea.", "redsea", 0, 90,
      "This official Indian Navy film shows its operations against piracy at sea.", "Indian Navy (X) 23 Mar 2024 ; Indian Navy (X) 17 Mar 2024"),
 ch("NAVY", "Kochi, Kerala", "INS Vikrant: the carrier India built", "Now, the jewel of the fleet: INS Vikrant, the first aircraft carrier designed and built in India.",
    "2022", "INS Vikrant commissioned", ["Built by Cochin Shipyard", "Largest warship built in India", "New naval ensign the same day"], S_VIK, [
   ("For decades, India bought its aircraft carriers from other countries.", "q:aircraft carrier at sea aerial|carrier,sea"),
   ("Then Indian designers and Cochin Shipyard took up the challenge of building one at home.", "vik_special"),
   ("On the second of September twenty twenty-two, Prime Minister Narendra Modi commissioned INS Vikrant at Kochi.", "modi_vik22"),
   ("It is the largest warship ever built in India, with hundreds of Indian companies supplying its parts.", ("vik_special", 30)),
   ("On the same day, the Navy got a new ensign, with a design inspired by the seal of Chhatrapati Shivaji Maharaj, the great Maratha builder of a navy.", ("modi_vik22", 60)),
   ("With INS Vikramaditya, India now operates two aircraft carriers.", "steampast"),
   ("In October twenty twenty-five, Prime Minister Modi spent Diwali with sailors on board INS Vikrant, watching fighters take off from its deck.", "modi_deck"),
   ("He called the carrier India's pride and a testimony to the hard work and talent of twenty-first century India.", "modi_walk"),
 ]),
 film("Off the coast of Goa", "Official film: Diwali on INS Vikrant", "Here are the highlights from that day on INS Vikrant, shared by the Prime Minister.", "modi_vik25", 0, 90,
      "This official video shows the Prime Minister's visit to INS Vikrant.", "Narendra Modi (X) 20 Oct 2025 ; PMO India (X) 20 Oct 2025 (INS Vikrant is a testimony to 21st-century India)"),
 ch("NAVY", "INS Vikrant", "Rafale Marine and new wings at sea", "A carrier is only as strong as the aircraft on its deck. That is where the Rafale Marine comes in.",
    "26", "Rafale Marine jets ordered", ["Deal signed April 2025", "Deliveries to be completed by 2030", "First landing on Vikrant: 29 Oct 2026"], S_AIR, [
   ("In April twenty twenty-five, India and France signed an agreement for twenty-six Rafale Marine fighter jets for the Navy.", "rafale2"),
   ("Twenty-two are single-seat fighters and four are twin-seat trainers, and the Defence Ministry says all will be delivered by twenty thirty.", "q:fighter jet aircraft carrier deck|fighter,carrier"),
   ("On the twenty-ninth of October this year, a Rafale Marine landed on INS Vikrant for the first time, on its very first attempt.", "rafale_v"),
   ("The trials mark a big step towards a full fighter wing on India's home-built carrier.", "rafale1"),
   ("The Navy has also brought in twenty-four modern MH-60R helicopters, which hunt submarines and rescue people at sea.", "inas335"),
   ("The second squadron of these helicopters was commissioned in Goa in December twenty twenty-five.", ("inas335", None)),
   ("And the Navy Chief says the plan for a third aircraft carrier is very much alive.", "cns"),
   ("In his words, we have not dropped it, we will pursue it, because three carriers allow India to keep one ready on each coast.", "steampast"),
 ]),
 ch("NAVY", "Indian shipyards", "A builder's Navy: warships made in India", "The biggest change of the last ten years? India's warships are now being built in Indian shipyards.",
    "46", "ships being built in Indian shipyards", ["11 warships commissioned since last Navy Day", "Goal: fully self-reliant by 2047", "Budget about ₹1.09 lakh crore"], S_BUILD, [
   ("Since the last Navy Day, the Navy has commissioned eleven new warships.", "dsc"),
   ("They include three advanced stealth frigates of the Nilgiri class, four ships that hunt submarines in shallow water, and the Navy's first multi-purpose vessel.", ("samarthak", 5)),
   ("Four more ships were delivered just last month and will join the fleet soon.", "anjadip"),
   ("Today, forty-six ships and platforms are being built in Indian shipyards, from Mumbai and Goa to Kolkata and Kochi.", "ngopv_gsl"),
   ("This year alone, new offshore patrol vessels were launched at Goa Shipyard and at Garden Reach in Kolkata.", "ngopv_grse"),
   ("Each launch means work for thousands of engineers, welders and small suppliers across the country.", ("ngopv_v", 5)),
   ("The Navy's net budget this year is about one point zero nine lakh crore rupees.", "q:shipyard workers welding steel india|shipyard,welding"),
   ("The Navy has set itself a goal: to be fully self-reliant by twenty forty-seven, in step with the vision of a developed India.", ("indig", 10)),
 ]),
 ch("NAVY", "Mumbai, Maharashtra", "Three warships in one day", "One day in Mumbai showed how far Indian shipbuilding has come.",
    "3", "frontline warships commissioned together", ["Destroyer, frigate and submarine", "15 January 2025, Mumbai", "Twin frigates followed in August 2025"], S_PM3, [
   ("On the fifteenth of January twenty twenty-five, Prime Minister Narendra Modi commissioned three frontline combat vessels together in Mumbai.", "pmo_three"),
   ("They were the destroyer INS Surat, the stealth frigate INS Nilgiri and the submarine INS Vaghsheer.", ("tri", 5)),
   ("It was the first time a destroyer, a frigate and a submarine were commissioned on the same day.", ("tri", 15)),
   ("In August that year, two more Indian-built frigates, INS Udaygiri and INS Himgiri, were commissioned together.", ("mahe", 20)),
   ("Ships of this class are built with modern stealth shapes that make them harder to detect on radar.", ("mahe", 50)),
   ("This year, more sisters of the Nilgiri class have joined, and the sixth, Mahendragiri, has told its story in the Navy's own film.", ("mahe", 80)),
 ]),
 film("Mumbai, Maharashtra", "Official film: the journey of a warship", "Watch the journey of the frigate Mahendragiri, from design to the sea.", "mahe", 0, 80,
      "This official film shows how the frigate Mahendragiri was built in India.", "Indian Navy (X) 11 Jul 2026 ; DD India 2 Dec 2026 (three Project 17A frigates commissioned in the past year)"),
 ch("NAVY", "Arabian Sea", "Ready when it matters, and growing to 230 ships", "A strong Navy stops trouble before it starts. It was seen in May twenty twenty-five, and the fleet is now set to grow.",
    "230", "ships planned, with about 500 aircraft", ["Today: 154 ships, about 269 aircraft", "Carrier group forward in Op Sindoor", "Two submarine projects at an advanced stage"], S_SINDOOR + " ; " + S_BUILD + " ; " + S_PC, [
   ("During Operation Sindoor in May twenty twenty-five, India's carrier battle group moved forward into the Arabian Sea.", "modi_airdemo"),
   ("Officials said at the time that the Navy's posture kept Pakistan's naval units close to their own harbours.", "steampast"),
   ("The Navy was ready to act if needed, and its presence alone sent a clear message.", ("ocean", 150)),
   ("Asked about China, the Navy Chief said China has not posed a naval threat to India so far, but we are ready, and we will continue to be ready.", "cns"),
   ("He said India builds its strength to meet any threat, not to target any single country.", ("cns", 20)),
   ("Today, the Navy has one hundred and fifty-four ships and about two hundred and sixty-nine aircraft.", "malabar"),
   ("Its long-term plan is a Navy of two hundred and thirty ships with about five hundred aircraft.", ("malabar", 15)),
   ("Two new submarine projects are at an advanced stage, and the Navy wants two or three submarine production lines in Indian shipyards, including for boats of Indian design.", "q:submarine surfacing at sea|submarine,sea"),
   ("India's strategic submarine programme is moving ahead too, with each boat to be commissioned only after full trials.", "q:submarine underwater ocean|submarine,ocean"),
   ("A bigger fleet means more ships ready at any time, across both the Arabian Sea and the Bay of Bengal.", ("malabar", 30)),
 ]),
 ch("NAVY", "Indian Ocean", "A friend in need across the ocean", "The Navy is not only about strength. It is often the first to help when there is trouble at sea.",
    "FIRST", "responder in the Indian Ocean", ["Fires fought, crews rescued", "Friends trained and supported", "MAHASAGAR vision"], S_HELP, [
   ("In June twenty twenty-five, a tanker caught fire in the North Arabian Sea, and an Indian warship's crew boarded it to fight the blaze and save the ship.", "fire"),
   ("In June this year, the frigate INS Trikand raced to help a merchant ship that sent a distress call about a likely pirate attack.", "trikand"),
   ("In July, the Navy went to the aid of a bulk carrier sailing from Aden, with an Indian among its twenty-one crew, after it sent an alert about an attempted attack.", "escort"),
   ("India's vision for the region, announced by Prime Minister Narendra Modi in Mauritius in March twenty twenty-five, is called MAHASAGAR.", "modi_wave"),
   ("It stands for mutual and holistic advancement for security and growth across regions.", "q:indian ocean island coastline aerial|island,ocean"),
   ("The Navy also exercises with friendly navies, like Japan, the United States and Australia in Exercise Malabar this November.", "malabar_p"),
   ("When neighbours face cyclones, earthquakes or emergencies, Indian ships often arrive first with food, water and medical help.", "q:navy sailors relief supplies boxes|relief,supplies"),
 ]),
 film("Indian Ocean", "Official film: the Indian Navy across the oceans", "Here is a short report from the Indian Navy on its ships across the world's oceans.", "ocean", 0, 90,
      "This official Indian Navy report shows its ships across the oceans.", "Indian Navy (X) 12 Nov 2026 ; DD India 2 Dec 2026 (about 100 ships on mission deployments in a year)"),
 ch("NAVY", "Goa", "Nari Shakti at sea", "Some of the Navy's proudest moments now belong to its women.",
    "77", "women officers serving on warships", ["One woman officer in command of a ship", "2,384 women Agniveers", "All branches open except submarines"], S_WOMEN, [
   ("Today, every branch of the Navy is open to women, except submarines, and the Navy hopes to open those too in future.", "tarini_crew"),
   ("Seventy-seven women officers are serving on warships, and one of them commands a ship.", "q:indian navy woman officer uniform|navy,woman"),
   ("Two thousand three hundred and eighty-four women serve as Agniveers.", ("chilka", 20)),
   ("Two officers, Lieutenant Commander Dilna K and Lieutenant Commander Roopa A, sailed around the world on the small sailing boat INSV Tarini.", "tarini_crew"),
   ("Their eight-month voyage took them across three oceans and through some of the roughest waters on the planet.", "tarini_v"),
   ("They faced giant waves, freezing winds and long weeks with no land in sight, and they handled every repair themselves.", ("tarini_v", 20)),
   ("They returned to Goa in May twenty twenty-five to a hero's welcome.", "tarini_call"),
   ("Prime Minister Narendra Modi spoke to them on Mann Ki Baat and praised their courage.", "modi_jets"),
   ("Their journey is now inspiring young girls across India to look at the sea as a career.", ("tarini_eq", 5)),
 ]),
 ch("NAVY", "Ezhimala & Odisha", "The young sailors of a new India", "Every ship needs people. Here is the next generation of India's sailors.",
    "3,358", "trainees passed out at INS Chilka", ["Largest Agniveer batch so far", "427 trainees at the Naval Academy", "President reviewed the parade"], S_PEOPLE, [
   ("Last month, three thousand three hundred and fifty-eight trainees passed out at INS Chilka in Odisha.", "chilka"),
   ("The Navy says it is the largest batch of Agniveers it has ever trained.", ("chilka", 30)),
   ("On the twenty-eighth of November, President Droupadi Murmu reviewed the passing out parade at the Indian Naval Academy in Ezhimala, Kerala.", "president"),
   ("Four hundred and twenty-seven trainees took their final steps there, the Antim Pag, as they began their journey as officers.", "ina"),
   ("These young men and women come from small towns and big cities across India.", ("ina", 30)),
   ("After training, they serve on ships, submarines, aircraft and shore bases, learning skills from engineering to electronics.", ("chilka", 45)),
   ("For many families, a son or daughter in Navy whites is a matter of great pride.", ("ina", 60)),
   ("At the parade, the new officers were reminded that the uniform they wear carries the trust and expectations of the nation.", ("president", 60)),
 ]),
 ch("NAVY", "India", "The challenges ahead", "Of course, the road ahead has real challenges, and the Navy is open about them.",
    "2047", "target year for full self-reliance", ["Build ships faster", "More submarines", "Third carrier decision"], S_PC + " ; " + S_BUILD, [
   ("Growing from one hundred and fifty-four ships to two hundred and thirty will need shipyards to build faster and deliver on time.", "q:shipyard cranes ship construction|shipyard,cranes"),
   ("New submarines take many years to design and build, so the decisions taken today will shape the Navy of the twenty-thirties.", "q:submarine at sea surface|submarine,sea"),
   ("The third aircraft carrier still needs a final go-ahead and funding.", "steampast"),
   ("Modern warships also need Indian-made engines, sensors and weapons, and the Navy is working with start-ups and industry on new technology.", ("indig", 5)),
   ("Foreign navies are present in the Indian Ocean in larger numbers than before, so watching the seas never stops.", ("ocean", 180)),
   ("The Navy's answer is to keep building in India, keep training its people, and keep working with friendly navies.", "mangrol_p"),
   ("If the plan holds, the India of twenty forty-seven will have a Navy that is built, armed and run by Indians.", "steampast"),
 ]),
 film("Kochi, Kerala", "Official film: Navy Day 2026 is here", "Navy Day celebrations include a spectacular operational demonstration. Here is a preview from the Southern Naval Command.", "opdemo", 0, 49,
      "This official preview shows the Navy Day operational demonstration.", "Southern Naval Command (X) 29 Nov 2026 ; Western Naval Command (X) 29 Nov 2026 (Navy Day operational demo, Gateway of India)"),
 ch("NAVY", "India", "Recap: what it means for you", "Let us recap, and see what all this means for you.",
    "RECAP", "Navy Day, 4 December", ["Fuel and gas kept moving", "Ships made in India", "Careers for young Indians"], S_URJA + " ; " + S_RED + " ; " + S_BUILD + " ; " + S_WOMEN, [
   ("Twenty Indian warships are guarding the western Arabian Sea, and thirty-three fuel and cargo ships have been brought safely through Hormuz.", "escort"),
   ("In the Red Sea and the Gulf of Aden, the Navy has kept thousands of merchant ships safe from attacks and pirates.", ("redsea", 80)),
   ("INS Vikrant, the carrier built in India, now has Rafale Marine jets landing on its deck.", "rafale1"),
   ("Forty-six ships are being built in Indian shipyards, creating jobs across the country.", "ngopv_first"),
   ("For you, it means the fuel, gas and goods you depend on keep reaching India, even when wars break out far away.", "q:indian family dinner home|family,home"),
   ("For young Indians, the Navy is a career open to both men and women, as Agniveers and as officers.", "ina"),
   ("This Navy Day, as the theme says, safe seas mean a prosperous India.", ("theme", 35)),
   ("Thank you for watching this VNN Special on the Indian Navy.", "opdemo"),
 ]),
]

if __name__ == "__main__":
    d = feature(6, "navy_day", "Navy Day 2026: the Navy that guards India's oil, trade and people", "VNN Special",
            "Hello and welcome to VNN English. This is a VNN Special. On the eve of Navy Day, we explain how the Indian Navy is guarding India's oil and trade in a time of war, building its own warships, and what it all means for you.",
            CH, MEDIA, youtube={
                'title': "Indian Navy Explained: 20 Warships Guard India's Oil | Navy Day 2026 | VNN Special",
                'hook': '20 WARSHIPS ON GUARD', 'hook2': 'NAVY DAY 2026',
                'first': "How the Indian Navy is guarding India's oil and LPG ships through the Strait of Hormuz under Operation Urja Suraksha, fighting pirates in the Red Sea, building 46 warships in Indian shipyards, INS Vikrant and Rafale Marine – Navy Day 2026 explained.",
                'tags': ['Indian Navy', 'Navy Day 2026', 'Navy Day', 'Operation Urja Suraksha', 'Strait of Hormuz', 'INS Vikrant', 'Rafale Marine', 'Admiral Krishna Swaminathan', 'Indian Navy warships', 'third aircraft carrier', 'Make in India warships', 'Navy Chief press conference', 'Red Sea piracy Indian Navy', 'Agniveer Navy'],
                'hashtags': ['#IndianNavy', '#NavyDay2026', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'Defence',
                'trend_signal': "YouTube search 'indian navy' this week: Navy Chief's pre-Navy Day Q&A, '20 warships to Hormuz' explainer, Rafale Marine, third carrier; Navy Day 4 Dec"})
    # this Special's own dates (the shared _lib writes the first batch's 2 Dec dates)
    d["feature"].update(made="3 Dec 2026", facts_as_of="3 Dec 2026")
    json.dump(d, open(__file__.replace("src_6_navy.py", "6_navy_day.json"), "w"), ensure_ascii=False, indent=1)
