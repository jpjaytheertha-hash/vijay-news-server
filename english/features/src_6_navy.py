"""VNN Special 6 (Specials v2 format, Vijay 3 Dec 14:16) – Navy Day 2026: how India built a Navy that guards its oil, its trade and its people. Facts as of 3 Dec 2026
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

# Specials v2 (Vijay, 3 Dec 2026 14:16: "very lengthy and boring … make it interesting"): cold-open hook, 8 story acts
# with curiosity titles, each opening on a scene or question and ending on a hook into the next act, official films as
# breaks, 15-18 min.
CH = [
 ch("NAVY", "Strait of Hormuz", "The war zone at India's fuel door", "Act one. The war zone at India's fuel door.",
    "33", "ships brought through Hormuz", ["20 warships on guard", "Operation Urja Suraksha", "Over ₹16,000 crore cargo"], S_URJA + " ; " + S_PC, [
   ("Picture a tanker full of cooking gas, stuck at the mouth of a war zone.", "q:lpg gas carrier ship sea|lpg,carrier"),
   ("Its crew is Indian, its cargo is for Indian kitchens, and missiles are flying in the region.", "q:oil tanker sailing ocean aerial|tanker,ocean"),
   ("That was the situation near the Strait of Hormuz in early twenty twenty-six, when conflict flared in West Asia.", "q:strait of hormuz ships aerial|ships,sea"),
   ("This narrow passage carries a large share of the oil and gas India buys from the Gulf.", "q:oil tanker port terminal|tanker,terminal"),
   ("In March, the Navy launched Operation Urja Suraksha, which means energy security.", ("ocean", 90)),
   ("Indian warships met ships carrying crude oil, cooking gas and natural gas at sea, and stayed close to them all the way.", "escort"),
   ("So far, thirty-three ships have come through safely.", "q:warship escorting cargo ship|warship,ship"),
   ("Together, they carried cargo and oil worth more than sixteen thousand crore rupees.", "q:container ship port cranes india|container,port"),
   ("Today, twenty Indian warships are standing guard in the western Arabian Sea.", "trikand"),
   ("Navy Chief Admiral Krishna Swaminathan shared these numbers on the second of December, ahead of Navy Day.", "cns"),
   ("He said the Navy is ready twenty-four hours a day, seven days a week.", ("cns", 20)),
   ("For you, it meant gas and fuel kept reaching India, even with a conflict next door.", "q:indian woman cooking gas stove kitchen|kitchen,gas"),
   ("But Hormuz was not the Navy's first test at sea.", ("ocean", 30)),
   ("A few years earlier, it took on pirates, two thousand six hundred kilometres from home.", "ruen"),
 ]),
 film("Indian Ocean", "Official film: Surakshit Sagar, Samriddh Bharat", "The Indian Navy's film for Navy Day: Surakshit Sagar, Samriddh Bharat, safe seas, prosperous India.", "theme", 0, 46,
      "This official Navy Day film carries the theme safe seas, prosperous India.", "Indian Navy Media (X) 29 Nov 2026 ; DD India 2 Dec 2026 (Navy Day 2026 theme)"),
 ch("NAVY", "Arabian Sea", "Forty hours: the pirates who gave up", "Act two. Forty hours: the pirates who gave up.",
    "35", "pirates surrendered", ["Ship hijacked by Somali pirates", "INS Kolkata led", "17 crew rescued"], S_RUEN + " ; " + S_RED, [
   ("In twenty twenty-three, Somali pirates hijacked a cargo ship called Ruen.", "ruen"),
   ("They planned to use it as a mother ship, to attack other vessels far out at sea.", "ruen_v2"),
   ("In March twenty twenty-four, the Indian Navy found it.", ("ruen_v", 2)),
   ("The destroyer INS Kolkata, built in India, moved in, with drones and aircraft watching from above.", ("ruen_v", 8)),
   ("Then marine commandos were dropped into the sea from an Air Force transport plane, far from any land.", ("redsea", 42)),
   ("For about forty hours, the pressure did not stop.", ("redsea", 60)),
   ("Then all thirty-five pirates surrendered.", ("redsea", 98)),
   ("Seventeen crew members walked free, unharmed.", ("ruen_v", 14)),
   ("Ruen was one mission among many.", "q:navy patrol ship ocean|patrol,ship"),
   ("Since attacks on ships began in the Red Sea in October twenty twenty-three, more than forty-nine Indian warships have been deployed there.", ("redsea", 5)),
   ("They have helped four hundred and ninety-two merchant ships pass safely.", "q:cargo ship red sea|cargo,ship"),
   ("In the Gulf of Aden, Indian warships have escorted nearly three thousand nine hundred merchant ships since two thousand and eight.", "malabar_p"),
   ("Just last month, a forward-deployed Indian warship helped free a hijacked fishing vessel named Azini.", "trikand"),
   ("To understand why India's Navy fights like this, we have to go back to one night in nineteen seventy-one.", ("theme", 20)),
 ]),
 film("Arabian Sea", "Official film: the Navy against piracy", "Watch the Indian Navy's own film on its operations against piracy.", "redsea", 0, 75,
      "This official Indian Navy film shows its operations against piracy at sea.", "Indian Navy (X) 23 Mar 2024 ; Indian Navy (X) 17 Mar 2024"),
 ch("NAVY", "Karachi, 1971", "The night of Trident: why the fourth of December", "Act three. The night of Trident: why the fourth of December.",
    "1971", "Operation Trident", ["Missile boats struck Karachi", "Night of 4 December", "Now celebrated as Navy Day"], S_1971, [
   ("It is the fourth of December, nineteen seventy-one, and India and Pakistan are at war.", "q:sea waves dark night ocean|night,ocean"),
   ("Small Indian missile boats slip through the dark towards Karachi, Pakistan's main port.", "q:navy ship at sea night lights|navy,night"),
   ("They fire their missiles.", ("theme", 16)),
   ("Pakistani ships sink, and fuel tanks in Karachi harbour burn through the night.", "q:fire flames night smoke|fire,smoke"),
   ("Not a single Indian sailor is lost.", ("theme", 25)),
   ("That raid was called Operation Trident, and that is why India celebrates Navy Day on the fourth of December.", ("modi_navyday", 5)),
   ("Prime Minister Narendra Modi greets the Navy on this day every year, calling it synonymous with courage and determination.", "modi_wave"),
   ("Fifty-five years later, the Navy's biggest weapon was built in India itself.", "steampast"),
 ]),
 ch("NAVY", "Kochi, Kerala", "The carrier India built itself", "Act four. The carrier India built itself.",
    "2", "aircraft carriers today", ["INS Vikrant, built at Kochi", "26 Rafale Marine jets", "Third carrier: 'not dropped'"], S_VIK + " ; " + S_AIR, [
   ("For decades, India bought its aircraft carriers from other countries.", "q:aircraft carrier at sea aerial|carrier,sea"),
   ("Then Indian designers and Cochin Shipyard set out to build one at home.", "vik_special"),
   ("On the second of September twenty twenty-two, Prime Minister Narendra Modi commissioned INS Vikrant at Kochi.", "modi_vik22"),
   ("It is the largest warship ever built in India.", ("vik_special", 30)),
   ("On the same day, the Navy got a new ensign, inspired by the seal of Chhatrapati Shivaji Maharaj.", ("modi_vik22", 60)),
   ("In October twenty twenty-five, Prime Minister Modi spent Diwali on board, watching fighters roar off its deck.", "modi_deck"),
   ("Now picture a new French-built jet landing on that deck for the very first time.", "rafale1"),
   ("That happened on the twenty-ninth of October this year, when a Rafale Marine landed on INS Vikrant on its first attempt.", "rafale_v"),
   ("India has ordered twenty-six of these jets, and the Defence Ministry says all will arrive by twenty thirty.", "rafale2"),
   ("Twenty-four new MH-60R helicopters, which hunt submarines and rescue people, have joined too.", "inas335"),
   ("And the Navy Chief wants one more carrier.", "cns"),
   ("In his words: we have not dropped it, we will pursue it.", ("cns", 20)),
   ("Three carriers mean one can always be ready on each coast.", ("steampast", None)),
 ]),
 film("Off the coast of Goa", "Official film: Diwali on INS Vikrant", "Here are highlights from that Diwali on INS Vikrant, shared by the Prime Minister.", "modi_vik25", 0, 60,
      "This official video shows the Prime Minister's visit to INS Vikrant.", "Narendra Modi (X) 20 Oct 2025 ; PMO India (X) 20 Oct 2025 (INS Vikrant is a testimony to 21st-century India)"),
 ch("NAVY", "Indian shipyards", "Three warships in one day", "Act five. Three warships in one day.",
    "46", "ships being built in India", ["11 warships commissioned this year", "Goal: self-reliant by 2047", "Budget about ₹1.09 lakh crore"], S_BUILD + " ; " + S_PM3, [
   ("Here is a question: how many warships can India commission in a single day?", "dsc"),
   ("On the fifteenth of January twenty twenty-five, the answer was three.", ("tri", 5)),
   ("Prime Minister Narendra Modi commissioned a destroyer, a frigate and a submarine together in Mumbai: INS Surat, INS Nilgiri and INS Vaghsheer.", "modi_walk"),
   ("It was the first time all three kinds were commissioned on the same day.", ("tri", 15)),
   ("Since the last Navy Day alone, eleven more warships have joined the fleet.", "anjadip"),
   ("They include three stealth frigates, four craft that hunt submarines in shallow water, and the Navy's first multi-purpose vessel.", ("samarthak", 5)),
   ("Four more were delivered last month.", ("mangrol", 10)),
   ("Right now, forty-six ships and platforms are being built in Indian shipyards, from Mumbai and Goa to Kolkata and Kochi.", "ngopv_gsl"),
   ("Each launch means work for thousands of engineers, welders and small suppliers.", "ngopv_grse"),
   ("The Navy's net budget this year is about one point zero nine lakh crore rupees.", "q:shipyard workers welding steel india|shipyard,welding"),
   ("Its goal is to be fully self-reliant by twenty forty-seven.", ("indig", 10)),
   ("But ships are only half the story, because a Navy must also be ready to stop a war before it starts.", ("mahe", 50)),
 ]),
 ch("NAVY", "Arabian Sea", "Ready, not reckless", "Act six. Ready, not reckless.",
    "230", "ships planned, with 500 aircraft", ["Today: 154 ships", "About 269 aircraft", "More submarines planned"], S_SINDOOR + " ; " + S_BUILD + " ; " + S_PC, [
   ("May twenty twenty-five: Operation Sindoor.", "modi_airdemo"),
   ("India's carrier battle group moves forward into the Arabian Sea.", ("modi_airdemo", 5)),
   ("Officials said at the time that this posture kept Pakistan's naval units close to their own harbours.", "steampast"),
   ("Its presence alone sent a clear message.", ("ocean", 150)),
   ("What about China?", "q:navy ship radar sea|radar,ship"),
   ("The Navy Chief said China has not posed a naval threat to India so far, but we are ready, and we will continue to be ready.", "cns"),
   ("Today the Navy has one hundred and fifty-four ships and about two hundred and sixty-nine aircraft.", "malabar"),
   ("The plan is a Navy of two hundred and thirty ships and about five hundred aircraft.", ("malabar", 15)),
   ("Two new submarine projects are at an advanced stage, and the Navy wants two or three submarine production lines at home.", "q:submarine surfacing at sea|submarine,sea"),
   ("It also wants India to build submarines to its own design.", "q:shipyard dry dock vessel construction|shipyard,dock"),
   ("Ships and submarines matter, but the people who sail them matter most.", ("ina", 10)),
 ]),
 ch("NAVY", "Goa & Ezhimala", "Faces of the new Navy", "Act seven. Faces of the new Navy.",
    "77", "women officers on warships", ["One commands a ship", "2,384 women Agniveers", "3,358 trainees in one batch"], S_WOMEN + " ; " + S_PEOPLE, [
   ("Picture a small sailing boat in the Southern Ocean, giant waves all around, and only two people on board.", "tarini_v"),
   ("Those two were naval officers, Lieutenant Commander Dilna K and Lieutenant Commander Roopa A.", "tarini_crew"),
   ("For eight months, on INSV Tarini, they sailed around the world and fixed every problem themselves.", ("tarini_v", 20)),
   ("They returned to Goa in May twenty twenty-five to a hero's welcome.", "tarini_call"),
   ("Prime Minister Narendra Modi spoke to them on Mann Ki Baat and praised their courage.", "modi_jets"),
   ("Today, every branch of the Navy is open to women, except submarines.", ("tarini_eq", 5)),
   ("Seventy-seven women officers serve on warships, and one commands a ship.", "q:indian navy woman officer uniform|navy,woman"),
   ("Two thousand three hundred and eighty-four women serve as Agniveers.", ("tarini_eq", 20)),
   ("Last month, three thousand three hundred and fifty-eight trainees passed out at INS Chilka in Odisha, the largest Agniveer batch the Navy has trained.", "chilka"),
   ("On the twenty-eighth of November, President Droupadi Murmu reviewed the passing out parade at the Indian Naval Academy in Ezhimala.", "president"),
   ("Four hundred and twenty-seven cadets took their final steps there, the Antim Pag.", "ina"),
   ("So what does all of this mean for you?", ("ina", 60)),
 ]),
 film("Kochi, Kerala", "Official film: Navy Day 2026 is here", "A preview of this year's Navy Day operational demonstration, from the Southern Naval Command.", "opdemo", 0, 40,
      "This official preview shows the Navy Day operational demonstration.", "Southern Naval Command (X) 29 Nov 2026 ; Western Naval Command (X) 29 Nov 2026 (Navy Day operational demo, Gateway of India)"),
 ch("NAVY", "India", "What it means for you", "Act eight. What it means for you, and what to watch.",
    "95%", "of India's trade by volume goes by sea", ["Fuel and gas kept moving", "Jobs in Indian shipyards", "Careers for men and women"], S_SEA + " ; " + S_URJA + " ; " + S_BUILD + " ; " + S_PC, [
   ("About ninety-five percent of India's trade by volume moves by sea.", "q:container ship port cranes|container,cranes"),
   ("The phone in your hand and the medicine in your cupboard may have crossed an ocean.", "q:shipping containers stacked port|containers,port"),
   ("When the Navy keeps sea lanes open, it protects the prices you pay and the jobs in our factories.", "q:busy indian market shoppers|market,shoppers"),
   ("Every warship built at home means work in Indian shipyards and small firms.", "ngopv_first"),
   ("And for young Indians, the Navy is a career open to both men and women.", ("chilka", 45)),
   ("There are real challenges too.", ("ocean", 180)),
   ("Growing to two hundred and thirty ships means shipyards must build faster and deliver on time.", "q:shipyard cranes ship construction|shipyard,cranes"),
   ("New submarines take years, and the third carrier still needs a final go-ahead and funding.", "steampast"),
   ("Watch for the submarine decisions, the next ships to be commissioned, and the Rafale Marine deliveries.", "rafale1"),
   ("Thirty-three ships came home safely through a war zone this year.", "escort"),
   ("That is what this year's Navy Day theme means: safe seas, prosperous India.", ("theme", 35)),
 ]),
]

if __name__ == "__main__":
    d = feature(6, "navy_day", "33 ships through a war zone: inside India's Navy on Navy Day 2026", "VNN Special",
            "Thirty-three ships. More than sixteen thousand crore rupees of oil and cargo. All brought safely past a war zone by the Indian Navy. In this VNN Special: the pirates who surrendered after forty hours, the aircraft carrier India built itself, and the plan for a Navy of two hundred and thirty ships.",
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
