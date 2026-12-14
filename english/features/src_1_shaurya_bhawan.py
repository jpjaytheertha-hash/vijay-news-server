"""VNN Special 1 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: Shaurya Bhawan – the Indian Army leaves South Block. On 1 Dec 2026 the Chief of the Army Staff, General Dhiraj Seth,
dedicated Shaurya Bhawan (Delhi Cantonment; 40 acres, eight storeys, ~5,500 personnel; East and West Wings around a circular
core inspired by the Ashoka Chakra; GRIHA green building) to the Army, ending almost eight decades of Army Headquarters on
Raisina Hill. The arc: the moment (1 Dec, ADGPI film) -> South Block, a nearly century-old colonial building and an HQ scattered
over South Block, Sena Bhawan, hutments, R K Puram, Shankar Vihar (PM Modi at Seva Teerth, 13 Feb 2026) -> the plan (Rajnath
Singh's foundation stone 21 Feb 2020 as 'Thal Sena Bhawan', ADGPI's 2023 film: 'Our address from 2025', 27 months, design life
100 years) -> inside the building -> the 1971 surrender painting (removed Dec 2024 to the Manekshaw Centre, criticised by
veterans; back in the Chief's lounge at Shaurya Bhawan, Dec 2026, days before Vijay Diwas) -> the Chief and what one roof
changes -> South Block's next life (Yuge Yugeen Bharat Museum, Cabinet 11 Nov 2026, Rs 3,230 crore). Facts as of 11 Dec 2026.

Slot 1 replaces Special 1 'Army new shape' (made 2 Dec 2026, the oldest Special; lowest slot of the oldest).

Trend signal (11 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): Professor of How 'Finally! New Indian Army
Headquarters (3D)' 4.50M/4 d; Prabhjot Speaks 'INDIAN ARMY'S Rs 760 CRORE NEW HEADQUARTERS!' 864K/7 d; 24 News 'Soaring Pride!
Indian Army's Headquarters Inaugurated Across 40 Acres and 8 Floors' 383K/5 d; Prabhasakshi 'South Block se Shaurya Bhawan' 77K/7 d;
Bharat Tak architect interview 66K/1 d (~5.9M). Bigger but not chosen: Gukesh-Sindarov World Championship (title still open,
tie-break 12 Dec), Thiruparankundram temple row (communal angle), Delimitation (Special 10), plastic notes (Special 11).

Official films (all the owners' own uploads on X, checked on contact sheets every 3 s; music, no speech – no speaker straps):
 - ADGPI 1 Dec 2026: 'Chief of the Army Staff dedicates Shaurya Bhawan to the Indian Army' (34 s).
 - ADGPI 26 Apr 2023: 'The New Thal Sena Bhawan – Our Address from 2025' (125 s design film, captions).
 - ADGPI 16 Dec 2024: Vijay Diwas 1971 archive film (76 s).
LIMIT: no owner-uploaded clip of a person SPEAKING about the move was found (PM's Seva Teerth speech is an X broadcast/YouTube
only; Gen Dwivedi's painting remarks and the DD/ANI/PTI clips are outlet videos – banned). Their words are shown as quote cards
from PIB / ADGPI texts. No stock shots: official photos/videos and VNN graphics only."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
ARMY = "Indian Army ADGPI (X) • File photo"
ARMYV = "Indian Army ADGPI (X) • File video"
NM = "Narendra Modi (X) • File photo"
PIB = "PIB India (X) • File photo • Narendra Modi"
RS = "Rajnath Singh (X) • File photo"
MOD = "Ministry of Defence (X) • File photo"
MEDIA = {
    # --- films / official video (ADGPI's own uploads) ---
    # ADGPI 1 Dec 2026 (34 s, 1920x1080, music): 0 aerial + 'Chief of the Army Staff', 3 'dedicates Shaurya Bhawan to the Indian
    # Army', 6 car arrives, 9 Gen Seth walks in, 12-17 unveiling with religious teachers, 18 plaque group, 21-27 lobby, 30 night aerial.
    "ded": {"image": V.format("amplify_video/2127810608934584320/vid/avc1/1920x1080/kdQ_jxefitoSX6GH.mp4"), "credit": ARMYV},
    # ADGPI 26 Apr 2023 (125.5 s, 1280x720, music, captions): 0 'Thal Sena Bhawan New Delhi', 6 'inspired by the Indian Army
    # logo', 9 '40 acres', 18 site map next to the Manekshaw Centre, 21 'vision of PM for redevelopment of Central Vista',
    # 30 GRIHA-IV, 36 'design life of 100 years', 39 'earthquake resistant', 42 '5600 personnel', 51 lobby, 63 operations room,
    # 66 conference room, 69 workstations, 72 facility block, 78 library, 81 gardens, 87 'Dharam Chatrachhaya with
    # interconnecting bridges', 96 'parking for 3000 vehicles', 99 disabled friendly, 108 solar/SCADA, 111 '27 months', 120 logo.
    "tsb": {"image": V.format("ext_tw_video/1651028202058567680/pu/vid/1280x720/Ytq9rcvwctUi67UU.mp4?tag=12"), "credit": ARMYV},
    # ADGPI 16 Dec 2024 Vijay Diwas film (76.6 s, archive black-and-white, captions): 0-33 the war, 36 'a new nation was born',
    # 45 Gen Aurora and Sheikh Mujib, 60 'one of the largest surrenders', 63 Instrument of Surrender, 66 '16 Dec 1971', 69 logo.
    "v1971": {"image": V.format("ext_tw_video/1868472430626283520/pu/vid/avc1/1280x720/kl66hzu3zVbN0qdh.mp4?tag=12"), "credit": ARMYV},
    # --- photos ---
    # ADGPI 1 Dec 2026: unveiling, handshake, lobby
    "unveil": {"image": X.format("HYeAcGiawAA0Pr8"), "credit": ARMY},
    "shake": {"image": X.format("HYeAc0ZagAAvvzF"), "credit": ARMY},
    "lobby": {"image": X.format("HYeAdonb0AArdUT"), "credit": ARMY},
    # Rajnath Singh (X) 21 Feb 2020: foundation stone of 'Thal Sena Bhawan', Delhi Cantt
    "rs_stone": {"image": X.format("ERSC1HyUwAEGyNO"), "credit": RS},
    "rs_model": {"image": X.format("ERSC1H6VAAAdcDv"), "credit": RS},
    "rs_plan": {"image": X.format("ERSC1H-VAAAaev0"), "credit": RS, "textimg": True},
    "rs_speak": {"image": X.format("ERSC1IHU0AUnwSh"), "credit": RS},
    # ADGPI 16 Dec 2024: the 1971 surrender painting installed at the Manekshaw Centre
    "paint": {"image": X.format("Ge5oAqqXQAAbIr6"), "credit": ARMY},
    "paint_grp": {"image": X.format("Ge5oAtaWUAA8Ph2"), "credit": ARMY},
    "paint_hall": {"image": X.format("Ge5oAtdWcAABOXy"), "credit": ARMY},
    # PIB India (X) 14 Feb 2026 / Narendra Modi (X) 13 Feb 2026: Seva Teerth
    "st_plaque": {"image": X.format("HBGLxS7a8AEa4fJ"), "credit": PIB},
    "st_bldg": {"image": X.format("HBGLx7lakAQ1X3n"), "credit": PIB},
    "st_desk": {"image": X.format("HBGLzAPbkAABR3Y"), "credit": PIB},
    "nm_bldg": {"image": X.format("HBB8KqebYAENQNC"), "credit": NM},
    "nm_desk": {"image": X.format("HBB8M7zbMAAhJo_"), "credit": NM},
    # Narendra Modi (X) 11 Nov 2026: North and South Block (Yuge Yugeen Bharat Museum post)
    "blocks": {"image": X.format("HW23k7lbYAAlKMJ"), "credit": "Narendra Modi (X) • File photo"},
    # Ministry of Defence (X) 15 Mar 2024: Nausena Bhawan
    "nau1": {"image": X.format("GItpr4mXEAA3SBN"), "credit": MOD},
    "nau2": {"image": X.format("GItpr4oWcAA6w_Y"), "credit": MOD},
    "nau3": {"image": X.format("GItpr4nWcAAh0Vk"), "credit": MOD},
    # ADGPI 1 Apr 2026: Lt Gen Dhiraj Seth takes over as Vice Chief – National War Memorial, Guard of Honour at South Block, office
    "seth_nwm": {"image": X.format("HE0Q-Y8a4AAfK9y"), "credit": ARMY},
    "seth_walk": {"image": X.format("HE0Q-aIbMAAksSD"), "credit": ARMY},
    "sb_guard": {"image": X.format("HE0Q-Y5boAA7qDm"), "credit": ARMY},
    "seth_desk": {"image": X.format("HE0Q-aJa4AAL33v"), "credit": ARMY},
}

def FX(**k): return {"fx": k}

S_DED = ("Indian Army ADGPI (X) 1 Dec 2026 ('In a solemn ceremony, General Dhiraj Seth, COAS, dedicated Shaurya Bhawan to the "
         "Indian Army'; 40 acres; eight storeys; East and West Wings around a central circular structure inspired by the Ashoka "
         "Chakra; GRIHA-compliant; office space for approximately 5,500 personnel; multiple Directorates under one roof) ; "
         "PTI via ThePrint 2 Dec 2026 (dedicated; late-night X post on Tuesday; near the Manekshaw Centre; foundation stone "
         "Feb 2020 as Thal Sena Bhawan) ; ThePrint 1-2 Dec 2026 (moved out of South Block) ; Inshorts / Adda247 Dec 2026 ; https://x.com/adgpi/status/2127810692455825779 ; https://theprint.in/india/shaurya-bhawan-new-sprawling-complex-of-army-hq-dedicated-to-the-force/3115728/")
S_SB = ("PIB 13 Feb 2026 – English rendering of PM's speech at the inauguration of Seva Teerth and Kartavya Bhavan-1 & 2 (South and "
        "North Block 'nearly a century old', 'built as symbols of the British Empire'; ministries at over 50 locations; more than "
        "Rs 1,500 crore a year on rent; 8,000-10,000 employees moving between offices; buildings to be museums) ; IANS (X) 6 Aug "
        "2025 (Rs 1,500 crore rent) ; MoD statement via PTI / The Week 21 Feb 2020 and HT 22 Feb 2020 (Army HQ spread over South "
        "Block, Sena Bhawan, hutments area, R K Puram, Shankar Vihar) ; PIB 15 Mar 2024 + Tribune 16 Mar 2024 (Nausena Bhawan, "
        "Navy previously in 13 locations) ; Adda247 Dec 2026 (Army HQ in South Block for nearly eight decades) ; https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2227809 ; https://pib.gov.in/PressReleasePage.aspx?PRID=2015022 ; https://www.theweek.in/wire-updates/national/2020/02/21/del70-def-rajnath-2nld%20army-new%20hq.html")
S_PLAN = ("Rajnath Singh (X) 21 Feb 2020 ('Foundation stone for new Thal Sena Bhawan was laid in Delhi Cantt area today … dedicated "
          "to the courage and valour of those unsung heroes') ; PTI via Business Standard / The Week 21 Feb 2020 (nearly 39 acres; "
          "Department of Military Affairs to be housed there) ; Indian Army ADGPI (X) 26 Apr 2023 ('Our Address from 2025 … "
          "Construction commenced'; film: 40 acres, Army logo design, GRIHA-IV, design life 100 years, earthquake resistant, 5,600 "
          "personnel, 3,000 vehicles, 27 months) ; Delhi-NCR (X) Jul 2026 (5,600 personnel, parking 3,000 vehicles) ; ADGPI 1 Dec 2026 ; https://x.com/rajnathsingh/status/1230752513252413441 ; https://x.com/adgpi/status/1651028570133893120 ; https://business-standard.com/article/pti-stories/rajnath-singh-lays-foundation-stone-of-new-army-hq-building-120022100287_1.html")
S_IN = S_DED + (" ; Indian Army ADGPI (X) 26 Apr 2023 design film ; ADGPI (X) 4 Dec 2026 (Royal Bhutan Army COO Lt Gen Batoo "
                "Tshering at Shaurya Bhawan) + UNI (X) 4 Dec 2026 ; ADGPI (X) 9 Dec 2026 (French National Assembly defence "
                "committee delegation at Shaurya Bhawan) ; PIB 15 Mar 2024 (Nausena Bhawan)")
S_1971 = ("Indian Army ADGPI (X) 16 Dec 2024 (COAS General Upendra Dwivedi installed 'the iconic 1971 surrender painting to its most "
          "befitting place, The Manekshaw Centre'; 'over 93,000 Pakistani soldiers'; 'in just 13 days') ; Scroll / The Telegraph "
          "14 Dec 2024 (removed from the Chief's office, replaced by 'Karam Kshetra') ; ThePrint Dec 2024 + The Wire 2024 (veterans' "
          "criticism) ; PTI via The Week 5 Dec 2026 + ThePrint 5 Dec 2026 + Kerala Kaumudi 7 Dec 2026 (painting back in the COAS's "
          "meeting lounge at Shaurya Bhawan; brought there last month; installed 1 Dec) ; Swarajya Dec 2026 (ahead of Vijay Diwas) ; https://x.com/adgpi/status/1868545268557271273 ; https://www.theweek.in/wire-updates/national/2026/12/05/iconic-1971-war-painting-returns-to-army-chief-s-meeting-lounge.amp.html ; https://scroll.in/latest/1076853/scroll_in")
S_CHIEF = ("PIB 30 Jun 2026 (General Dhiraj Seth took over as the 31st Chief of the Army Staff from General Upendra Dwivedi) ; PIB "
           "13 Jun 2026 (appointment; NDA alumnus, Armoured Corps, commanded South Western and Southern Commands) ; ADGPI (X) 1 Apr "
           "2026 (took over as Vice Chief; Guard of Honour at South Block) ; Man Aman Singh Chhina (X) 14 Jun 2026 (commissioned "
           "into 2nd Lancers, Dec 1986) ; ADGPI (X) 1 Dec 2026 (institutional integration, functional efficiency, optimal resource "
           "utilisation) ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2279326&reg=3&lang=1 ; https://x.com/adgpi/status/2039304914531471740")
S_MUS = ("PTI via The Week 11 Nov 2026 + newsonair / DD News 11 Nov 2026 (CCEA approved the Yuge Yugeen Bharat Museum at the North "
         "and South Block complex, estimated Rs 3,230 crore) ; Narendra Modi (X) 11 Nov 2026 ('world's largest museum display "
         "area') ; PIB / pmindia 14 Feb 2026 (Cabinet resolution: North and South Blocks to be part of the Yuge Yugeen Bharat "
         "National Museum) ; PIB 13 Feb 2026 (PMO's new home Seva Teerth) ; PIB 15 Mar 2024 (Nausena Bhawan) ; https://www.theweek.in/wire-updates/national/2026/11/11/cabinet-nod-to-development-of-yuge-yugeen-bharat-museum-with-project-cost-of-rs-3-230-cr.amp.html ; https://x.com/narendramodi/status/2120552910933405942 ; https://newsonair.gov.in/cabinet-approves-development-of-yuge-yugeen-bharat-museum-to-showcase-indias-rich-cultural-heritage/")

CH = [
 ch("NATIONAL", "Delhi Cantonment", "The night the lights came on", "Act one. The night the lights came on.",
    "40 ACRES", "the Army's new home", ["Dedicated 1 December", "Eight storeys", "5,500 people"], S_DED, [
   ("Late on the first of December, the Indian Army posted a photograph of a building lit up in gold against the night sky of Delhi.", ("ded", 30)),
   ("That building is Shaurya Bhawan, the House of Valour, and it is now the headquarters of one of the largest armies on earth.", FX(type="title", kicker="1 December 2026", text="Shaurya Bhawan")),
   ("Earlier that day, in a solemn ceremony, the Chief of the Army Staff, General Dhiraj Seth, dedicated it to the Indian Army.", "unveil"),
   ("He unveiled the dedication plaque at the entrance, with senior officers beside him.", ("ded", 12)),
   ("The Chief, the Vice Chief and the Principal Staff Officers who run the Army's main branches have all moved in.", ("ded", 21)),
   ("For almost eight decades, the Army's top leadership had worked from South Block, on Raisina Hill, next to the seat of the government.", "sb_guard"),
   ("Now its new address is Delhi Cantonment, close to the Manekshaw Centre.", ("tsb", 18)),
   ("The complex is spread across forty acres of land.", FX(type="number", value=40, suffix=" ACRES", label="the Shaurya Bhawan complex", sub="Delhi Cantonment, New Delhi", kicker="The size")),
   ("It rises eight storeys, and it has office space for about five thousand five hundred people.", FX(type="number", value=5500, label="people under one roof", sub="eight storeys • office space for about 5,500 personnel • Indian Army", kicker="The scale")),
   ("Seen from the sky, it is built like the Army's own crest, two wings joined around a circle inspired by the Ashoka Chakra.", ("tsb", 6)),
   ("The Army calls it a symbol of pride, and a vision for the future.", FX(type="quote", text="A symbol of pride and a vision for the future.", name="Indian Army", role="ADGPI • 1 December 2026")),
   ("Within days, the Chief was receiving foreign military leaders there, and a famous war painting was back on the wall of his meeting room.", "shake"),
   ("So why did the Army leave one of the most famous buildings in India, and what does the move change?", "lobby"),
   ("First, watch the moment the Army dedicated its new home, in its own film.", ("ded", 0)),
 ]),
 film("Delhi Cantonment", "The dedication", "The Indian Army's own film of the dedication of Shaurya Bhawan.", "ded", 0, 34,
      "This official Army video shows the Chief of the Army Staff dedicating Shaurya Bhawan to the Indian Army.",
      S_DED, tag="OFFICIAL FILM"),
 ch("NATIONAL", "Raisina Hill, New Delhi", "A palace built for an empire", "Act two. A palace built for an empire.",
    "50+", "locations of ministries", ["Nearly a century old", "HQ in five places", "Rs 1,500 crore rent"], S_SB, [
   ("Picture Raisina Hill: two long red and cream sandstone blocks facing each other, with domes and colonnades.", "blocks"),
   ("North Block and South Block were built for the British government of India, and they are now nearly a century old.", FX(type="title", kicker="Raisina Hill", text="Nearly 100 years old")),
   ("After independence, South Block held the Prime Minister's Office, the Defence Ministry, the External Affairs Ministry, and the headquarters of the Army and the Navy.", "sb_guard"),
   ("Wars were planned there, and the biggest decisions on India's security were taken in its rooms.", "seth_desk"),
   ("In nineteen seventy-one, the war that freed Bangladesh was directed from these corridors.", "seth_walk"),
   ("But the Army had long outgrown it.", FX(type="title", kicker="The problem", text="Outgrown")),
   ("Its headquarters were spread over South Block, Sena Bhawan, a hutments area, R K Puram and Shankar Vihar, among other places.", FX(type="timeline", title="One headquarters, many addresses", items=[["1", "South Block"], ["2", "Sena Bhawan"], ["3", "Hutments area"], ["4", "R K Puram"], ["5", "Shankar Vihar"]], active=0)),
   ("Files, officers and meetings travelled across the city every day.", "seth_desk"),
   ("The Navy had it worse, working out of thirteen different locations until it got its own building in twenty twenty-four.", FX(type="versus", title="Navy headquarters in Delhi", left=["13", "OFFICES"], right=["1", "NAUSENA BHAWAN"], note="inaugurated in March 2024")),
   ("Across the government, ministries were working from more than fifty locations in Delhi.", FX(type="number", value=50, suffix="+", label="locations of central ministries in Delhi", sub="Prime Minister's speech at Seva Teerth • PIB", kicker="Scattered")),
   ("Prime Minister Narendra Modi says more than fifteen hundred crore rupees a year was spent just on rent.", FX(type="number", value=1500, prefix="Rs ", suffix=" CR", label="spent on rent every year", sub="for ministries' buildings • PM, Seva Teerth, February 2026", kicker="The cost")),
   ("Opening the new Prime Minister's Office, Seva Teerth, Prime Minister Modi spoke about what the old blocks stood for.", "st_plaque"),
   ("He said these structures were built as symbols of the British Empire, and that free India will now run from buildings of its own.", FX(type="quote", text="These structures were built as symbols of the British Empire.", name="Narendra Modi", role="Prime Minister • Seva Teerth, 13 February 2026")),
   ("For the Army, the answer began six years earlier, with a foundation stone in Delhi Cantonment.", "rs_stone"),
 ]),
 ch("NATIONAL", "Delhi Cantonment", "A crest in concrete", "Act three. A crest in concrete.",
    "27 MONTHS", "planned to build", ["Stone laid in 2020", "Built like the crest", "Design life 100 years"], S_PLAN, [
   ("Twenty-first of February, twenty twenty: Defence Minister Rajnath Singh lays the foundation stone of a building then called Thal Sena Bhawan.", "rs_stone"),
   ("He looks over the model with Army officers.", "rs_model"),
   ("Mr Singh wrote that the new headquarters would be dedicated to the courage and valour of the unsung heroes who gave their lives for the nation.", FX(type="quote", text="Dedicated to the courage and valour of those unsung heroes.", name="Rajnath Singh", role="Defence Minister • 21 February 2020")),
   ("The plan was simple to say and hard to build: bring the Army's scattered offices under one roof.", "rs_plan"),
   ("The Defence Minister also said the new Department of Military Affairs, under the Chief of Defence Staff, would be housed in this building.", "rs_speak"),
   ("In April twenty twenty-three, the Army released a film of the design, with one line: our address from twenty twenty-five.", ("tsb", 0)),
   ("The film showed a building shaped from the Army's logo.", ("tsb", 6)),
   ("Construction finally began in twenty twenty-three, three years after the stone was laid.", ("tsb", 21)),
   ("It promised a design life of one hundred years.", FX(type="number", value=100, suffix=" YEARS", label="design life of the building", sub="Indian Army design film, 2023", kicker="Built to last")),
   ("It is designed to resist earthquakes, in a city that sits in a high seismic zone.", ("tsb", 39)),
   ("Parking was planned for three thousand vehicles.", FX(type="number", value=3000, label="vehicles in the parking", sub="Indian Army design film, 2023", kicker="Parking")),
   ("The work was planned to take twenty-seven months.", FX(type="number", value=27, suffix=" MONTHS", label="planned construction time", sub="construction began in 2023", kicker="The plan")),
   ("The address from twenty twenty-five finally opened at the end of twenty twenty-six.", FX(type="versus", title="The Army's new address", left=["2025", "PLANNED"], right=["2026", "DEDICATED"], note="dedicated on 1 December 2026")),
   ("Here is how the Army itself showed its future home, three years before the move.", ("tsb", 9)),
 ]),
 film("Delhi Cantonment", "The plan, in the Army's own film", "The Indian Army's design film of its new headquarters.", "tsb", 0, 118,
      "This official Army video shows the design of the new Army headquarters in Delhi Cantonment.",
      S_PLAN, tag="OFFICIAL FILM"),
 ch("NATIONAL", "Shaurya Bhawan", "Inside the House of Valour", "Act four. Inside the House of Valour.",
    "5,500", "personnel under one roof", ["East and West Wings", "Ashoka Chakra core", "Green building"], S_IN, [
   ("Walk in through the main entrance, and you are in a tall glass lobby where the Army's senior officers gathered on dedication day.", "lobby"),
   ("The building has two connected blocks, the East Wing and the West Wing.", FX(type="title", kicker="The layout", text="East Wing • West Wing")),
   ("They are built around a central circular structure inspired by the Ashoka Chakra, the wheel on India's national flag.", ("tsb", 87)),
   ("In the design film, bridges link the wings around that circle, so departments are a short walk apart.", ("tsb", 51)),
   ("The design plan showed a fully networked operations room and conference rooms with digital screens.", ("tsb", 63)),
   ("Many directorates of Army Headquarters now sit under this one roof.", FX(type="versus", title="Army Headquarters in Delhi", left=["5+", "ADDRESSES"], right=["1", "SHAURYA BHAWAN"], note="several directorates now under one roof")),
   ("The design film also showed a common library, a cafeteria, a creche and a health centre for the people who work there.", ("tsb", 72)),
   ("It is rated as a green building under India's own GRIHA system.", FX(type="title", kicker="GRIHA-compliant", text="A green building")),
   ("It runs on energy-efficient systems with renewable energy, harvests rainwater, and treats its own waste and sewage.", ("tsb", 108)),
   ("The Army also calls it smart and future-ready, with the latest technologies built in.", FX(type="title", kicker="Smart building", text="Future-ready")),
   ("Its old working name, Thal Sena Bhawan, simply meant the Army's building.", FX(type="versus", title="The name", left=["THAL SENA", "2020"], right=["SHAURYA", "2026"], note="Shaurya means valour")),
   ("Its new name, Shaurya Bhawan, means the House of Valour.", "unveil"),
   ("Three days after the dedication, the Chief welcomed the Royal Bhutan Army's Chief Operations Officer there, and a French parliamentary defence delegation followed.", "shake"),
   ("And in the Chief's meeting lounge, something old had come back.", FX(type="title", kicker="On the wall", text="A painting returns")),
 ]),
 ch("NATIONAL", "Shaurya Bhawan", "The painting that came home", "Act five. The painting that came home.",
    "93,000", "soldiers surrendered in 1971", ["16 December 1971", "Moved in 2024", "Back in 2026"], S_1971, [
   ("Dhaka, the sixteenth of December, nineteen seventy-one.", ("v1971", 63)),
   ("After a war of just thirteen days, the Pakistani commander, Lieutenant General A A K Niazi, signs the Instrument of Surrender.", FX(type="number", value=13, suffix=" DAYS", label="the 1971 war", sub="ended on 16 December 1971 in Dhaka", kicker="The war")),
   ("More than ninety-three thousand Pakistani soldiers lay down their arms, one of the largest military surrenders in history.", FX(type="number", value=93000, suffix="+", label="Pakistani soldiers surrendered", sub="Indian Army • a new nation, Bangladesh, was born", kicker="The surrender")),
   ("Sam Manekshaw, then the Army Chief and later India's first Field Marshal, had planned the campaign, and Lieutenant General J S Aurora accepted the surrender.", ("v1971", 45)),
   ("A painting of that moment hung for decades in the Army Chief's lounge in South Block.", "paint"),
   ("In December twenty twenty-four, it was taken down, and a new painting called Karam Kshetra, the Field of Deeds, took its place.", FX(type="title", kicker="December 2024", text="Karam Kshetra")),
   ("The Army said the nineteen seventy-one painting had been moved to its most befitting place, the Manekshaw Centre, named after the Field Marshal who led that war.", "paint_grp"),
   ("It said more people, from India and abroad, would see it there.", "paint_hall"),
   ("But many veterans and some political leaders criticised the decision, and said the painting belonged in the Chief's office.", FX(type="title", kicker="The objection", text="Veterans protest")),
   ("Two years later, as the headquarters moved, the painting moved too.", FX(type="timeline", title="Where the painting hung", items=[["Decades", "Chief's lounge, South Block"], ["Dec 2024", "Manekshaw Centre"], ["Dec 2026", "Chief's lounge, Shaurya Bhawan"]], active=2)),
   ("It now hangs in the meeting lounge of General Dhiraj Seth at Shaurya Bhawan.", "shake"),
   ("Foreign visitors to the new headquarters now sit in front of it.", "lobby"),
   ("Vijay Diwas, the day India marks that victory, falls on the sixteenth of December.", FX(type="title", kicker="16 December", text="Vijay Diwas")),
   ("This is how the Army itself remembers nineteen seventy-one.", ("v1971", 0)),
 ]),
 film("Dhaka", "Nineteen seventy-one", "The Indian Army's own film on the 1971 war and Vijay Diwas.", "v1971", 0, 75,
      "This official Army video recalls the 1971 war and the surrender in Dhaka on Vijay Diwas.",
      S_1971, tag="OFFICIAL FILM"),
 ch("NATIONAL", "Shaurya Bhawan", "The Chief who made the move", "Act six. The Chief who made the move.",
    "31st", "Chief of the Army Staff", ["Took over 30 June", "Armoured Corps", "One roof, faster work"], S_CHIEF, [
   ("The man who carried the Army out of South Block took charge only this summer.", "seth_nwm"),
   ("On the thirtieth of June twenty twenty-six, General Dhiraj Seth became the thirty-first Chief of the Army Staff, taking over from General Upendra Dwivedi.", FX(type="number", value=31, suffix="ST", label="Chief of the Army Staff", sub="General Dhiraj Seth • from 30 June 2026", kicker="The Chief")),
   ("He was commissioned into the Second Lancers, an armoured regiment, in nineteen eighty-six.", FX(type="timeline", title="General Dhiraj Seth", items=[["1986", "2nd Lancers"], ["Army Commander", "Two commands"], ["Apr 2026", "Vice Chief"], ["Jun 2026", "Army Chief"]], active=3)),
   ("As an Army Commander, he led both the South Western and the Southern Commands.", "seth_walk"),
   ("When he became Vice Chief in April, he received his Guard of Honour at South Block.", "sb_guard"),
   ("Eight months later, he opened the doors of the Army's new home.", "unveil"),
   ("The Army calls these years its decade of transformation, and this building is part of it.", "lobby"),
   ("So what changes when an Army headquarters comes under one roof?", FX(type="title", kicker="The real question", text="What changes?")),
   ("The Army lists three things: institutional integration, functional efficiency, and better use of resources.", FX(type="title", kicker="The Army's three goals", text="Integration • Efficiency • Resources")),
   ("In plain words, the people who plan operations, buy equipment, run training and look after soldiers now work along the same corridors.", ("tsb", 69)),
   ("Decisions that once needed a car ride across Delhi can now take a walk across a bridge.", ("tsb", 87)),
   ("The Navy made the same move in twenty twenty-four, from thirteen offices into Nausena Bhawan.", "nau1"),
   ("And the Army's headquarters is now a short drive from the Navy's, in the same part of Delhi Cantonment.", "nau2"),
   ("Which leaves one question: what happens to the old building on Raisina Hill?", "blocks"),
 ]),
 ch("NATIONAL", "Raisina Hill, New Delhi", "From war rooms to a museum", "Act seven. From war rooms to a museum.",
    "Rs 3,230 CR", "for the new museum", ["Seva Teerth for PMO", "Cabinet nod, November", "Open to the public"], S_MUS + " ; " + S_SB, [
   ("On the thirteenth of February this year, the Prime Minister's Office moved out of South Block into a new complex called Seva Teerth.", "nm_bldg"),
   ("Prime Minister Modi took his seat at his new desk there.", "nm_desk"),
   ("That day, the Cabinet resolved that North Block and South Block will become part of the Yuge Yugeen Bharat National Museum.", "st_bldg"),
   ("On the eleventh of November, the Cabinet approved the museum project at an estimated three thousand two hundred and thirty crore rupees.", FX(type="number", value=3230, prefix="Rs ", suffix=" CR", label="Yuge Yugeen Bharat Museum", sub="approved by the Cabinet, 11 November 2026", kicker="The museum")),
   ("The Prime Minister says it will give New Delhi the world's largest museum display area.", FX(type="quote", text="The world's largest museum display area.", name="Narendra Modi", role="Prime Minister • 11 November 2026")),
   ("It will tell the story of India's civilisation through thousands of years, from ancient knowledge, science and mathematics to architecture, art, languages and spirituality.", "blocks"),
   ("So the rooms where wars were planned will one day be open to you, as a visitor.", "sb_guard"),
   ("One by one, the government has left Raisina Hill.", FX(type="timeline", title="Leaving Raisina Hill", items=[["Mar 2024", "Navy: Nausena Bhawan"], ["Feb 2026", "PMO: Seva Teerth"], ["Dec 2026", "Army: Shaurya Bhawan"], ["Next", "Museum"]], active=2)),
   ("Supporters see the end of a colonial chapter, and offices that finally work together.", "st_plaque"),
   ("Critics of the wider Central Vista plan have long questioned its cost, and the old blocks are heritage buildings that must be conserved with care.", FX(type="title", kicker="The questions", text="Cost and heritage")),
   ("For the soldier on the border, the change is quieter: the people who back him up now sit together.", "seth_desk"),
   ("For almost eight decades, the Army was run from a building made for an empire.", "sb_guard"),
   ("Now it is run from a building shaped like its own crest, with the victory of nineteen seventy-one back on the Chief's wall.", ("ded", 30)),
 ]),
]

if __name__ == "__main__":
    d = feature(1, "shaurya_bhawan", "Shaurya Bhawan: the Army leaves South Block", "VNN Special",
                "For almost eight decades, the orders that moved India's Army came from one sandstone building on Raisina Hill. This month, the Army walked out of it. In this VNN Special: the new headquarters built in the shape of the Army's own crest, the war painting that came home to the Chief's office, and what the move means for soldiers and for you.",
                CH, MEDIA, youtube={
                    'title': "Shaurya Bhawan Explained: Indian Army's New Headquarters After South Block | VNN Special",
                    'hook': "THE ARMY LEFT SOUTH BLOCK", 'hook2': '40 ACRES • 5,500 PEOPLE • 1971 PAINTING',
                    'first': "Shaurya Bhawan, the Indian Army's new headquarters in Delhi Cantonment, explained: why the Army left South Block after almost eight decades, the 40-acre building shaped like the Army crest, the 1971 surrender painting back in the Army Chief's office, and South Block's future as the Yuge Yugeen Bharat Museum.",
                    'tags': ['Shaurya Bhawan', 'Indian Army new headquarters', 'Army headquarters Delhi', 'Shaurya Bhawan Delhi Cantonment', 'Thal Sena Bhawan', 'South Block', 'General Dhiraj Seth', '1971 surrender painting', 'Vijay Diwas', 'Yuge Yugeen Bharat Museum', 'Seva Teerth', 'Nausena Bhawan', 'Central Vista', 'Indian Army news'],
                    'hashtags': ['#ShauryaBhawan', '#IndianArmy', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Defence',
                    'trend_signal': "YouTube search, this week, by views (11 Dec 2026): Professor of How 'New Indian Army Headquarters (3D)' 4.50M/4 d; Prabhjot Speaks 'Indian Army's new headquarters' 864K/7 d; 24 News 'Indian Army's Headquarters Inaugurated Across 40 Acres and 8 Floors' 383K/5 d; Prabhasakshi 77K/7 d; Bharat Tak 66K/1 d"})
    d["feature"].update(made="11 Dec 2026", facts_as_of="11 Dec 2026 (Shaurya Bhawan dedicated 1 Dec 2026; museum approved 11 Nov 2026)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "1_shaurya_bhawan.json"), "w"), ensure_ascii=False, indent=1)
