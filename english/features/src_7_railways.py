"""VNN Special 7 (Specials v2 format, Vijay 3 Dec 14:16) – India's train revolution: the Vande Bharat Sleeper, Kavach, the Chenab
bridge, Amrit Bharat trains and stations, and India's first bullet train. Facts as of 4 Dec 2026.
Trend signal (4 Dec 2026): YouTube search, this week – 'indian railways': "Why Indian Railways Is Quietly Removing Generator Cars"
384K/4 days, "What Indian Railways Actually Changed in Amrit Bharat Coaches" 159K/1 day, B28 'bullet train coming soon' 21K/1 day;
'vande bharat sleeper': Bengaluru–Mumbai sleeper journey vlogs 59K/2 days, Delhi–Varanasi sleeper fare/timing videos, 'hit or flop
– 106% occupancy' (13 h); NHSRCL Surat–Bilimora energised (20–21 Nov) and B28 reveal (1 Nov). Family (1): how a Modi-government
programme is changing India – infrastructure. No railway Special exists yet (slots 1–6: Army, RBI, GST, Census, Labour, Navy)."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
RM_P, RM_V = "Ministry of Railways (X) • File photo", "Ministry of Railways (X) • File video"
MODI_P, MODI_V = "Narendra Modi (X) • File photo", "Narendra Modi (X) • File video"
HSR_V = "NHSRCL (X) • File video"
MEDIA = {
    # Ministry of Railways (X) – videos
    "blr_film": {"image": V.format("amplify_video/2116767957431021568/vid/avc1/1920x1080/Po8Mhxofb5RaYRqW.mp4"), "credit": RM_V},   # 1 Nov 2026 Bengaluru–Mumbai sleeper film 107 s: interiors, cab, 'advanced safety features', berths, Divyang toilet
    "blr_flag": {"image": V.format("amplify_video/2116813370997489664/vid/avc1/1280x720/5ilkV353I_jTit7D.mp4"), "credit": RM_V},   # 1 Nov 2026 Vaishnaw flags off at SMVT Bengaluru 27 s
    "blr_map": {"image": V.format("amplify_video/2116813594142932992/vid/avc1/1280x720/CvPZUg0dCC73dfi_.mp4"), "credit": RM_V},    # 1 Nov 2026 Vaishnaw with the route map 34 s
    "vns_sleeper": {"image": V.format("amplify_video/2116467278208528384/vid/avc1/1080x1920/8J8pa7LG-i1MCAvA.mp4"), "credit": RM_V}, # 31 Oct 2026 UP's first sleeper, Varanasi platform 19 s
    "kavach22": {"image": V.format("ext_tw_video/1499649435248119810/pu/vid/640x352/exlIyd2Evbk0ud5m.mp4"), "credit": RM_V},       # 4 Mar 2022 Kavach rear-end collision test, Vaishnaw in the cab 61 s
    "kavach4": {"image": V.format("amplify_video/2102619698017992704/vid/avc1/848x478/Y4mn72N6EzxHCo4p.mp4"), "credit": RM_V},     # 23 Sep 2026 Kavach 4.0 Malkajgiri–Kamareddi, cab display 38 s
    "amrit_exp": {"image": V.format("amplify_video/2011404955421442048/vid/avc1/1920x1080/Ew66TB4Po8kma1C1.mp4"), "credit": RM_V},  # 14 Jan 2026 Amrit Bharat Express film (train at ~9 s)
    "test180": {"image": V.format("ext_tw_video/2006382934719348736/pu/vid/avc1/360x640/M_tN5Qau5-BtA16w.mp4"), "credit": RM_V},   # 31 Dec 2025 sleeper touches 180 kmph in test
    # Ministry of Railways (X) – photos (cards with text: textimg)
    "card1": {"image": X.format("G9lGulGaMAUMl9Q"), "credit": RM_P, "textimg": True},   # 1 Jan 2026 'India's first Vande Bharat Sleeper' card
    "card2": {"image": X.format("G9lGulDaMAAJ6Iu"), "credit": RM_P, "textimg": True},   # features card: 16 coaches, 823 passengers, Kavach
    # Narendra Modi (X)
    "malda_film": {"image": V.format("amplify_video/2012503438492622849/vid/avc1/1920x1080/J1dAesj2iIIx4TRJ.mp4"), "credit": MODI_V},  # 17 Jan 2026 PM with students on board at Malda 188 s
    "malda_speech": {"image": V.format("amplify_video/2012454942234316800/vid/avc1/1280x720/a3Mjj59o2nJO4Ma8.mp4"), "credit": MODI_V}, # 17 Jan 2026 PM speech, Malda 134 s
    "malda_flag": {"image": X.format("G-3I4IuX0AAcCmW"), "credit": MODI_P},     # PM flags off the garlanded sleeper
    "malda_wave": {"image": X.format("G-3I4s4XMAABGF9"), "credit": MODI_P},     # PM at the coach window
    "malda_crowd": {"image": X.format("G-3I5YLXUAAV_pI"), "credit": MODI_P},    # PM with cheering passengers
    "malda_kids": {"image": X.format("G-3I6J8X0AAOPa1"), "credit": MODI_P},     # PM with students on the train
    "chenab_film": {"image": V.format("amplify_video/1931189233256968192/vid/avc1/1920x1080/aU4iWYSa9CWDnUrH.mp4"), "credit": MODI_V}, # 7 Jun 2025 J&K visit highlights 137 s
    "chenab_flag": {"image": X.format("Gsv8BnbXAAAANTU"), "credit": MODI_P},    # PM with the Tricolour on the Chenab bridge
    "chenab_arch": {"image": X.format("Gswf3xfXoAAv3RT"), "credit": MODI_P},    # PM on the deck, arch behind
    "chenab_valley": {"image": X.format("GswgCjjXAAA43hk"), "credit": MODI_P},  # bridge and valley
    "chenab_cab": {"image": X.format("GsxWul9bQAAowe3"), "credit": MODI_P},     # PM in the Vande Bharat cab
    "chenab_team": {"image": X.format("Gsv8UjMXkAAA3CK"), "credit": MODI_P},    # PM with the bridge builders
    # NHSRCL (X) – bullet train
    "hsr_cine": {"image": V.format("amplify_video/2127017011956035584/vid/avc1/1920x1080/S76hDVhsJ25OMX48.mp4"), "credit": HSR_V},   # 29 Nov 2026 cinematic glimpse of the corridor 16 s
    "hsr_power": {"image": V.format("amplify_video/2124076483832590336/vid/avc1/1080x1920/9Xm1AgZWn1E4uo1i.mp4"), "credit": HSR_V},  # 21 Nov 2026 Surat–Bilimora energised 41 s
    "hsr_progress": {"image": V.format("amplify_video/2122277012077514752/vid/avc1/1080x1920/dG3pb6Inzks8jYa5.mp4"), "credit": HSR_V}, # 16 Nov 2026 progress update 35 s
    "hsr_surat": {"image": V.format("amplify_video/2126287296102301696/vid/avc1/1080x1920/GBOg4IZ9eZHtpvp1.mp4"), "credit": HSR_V},  # 27 Nov 2026 Surat station 24 s
    "b28": {"image": V.format("amplify_video/2116862912321236993/vid/avc1/1080x1920/3c9w1LNAE1rcGUdc.mp4"), "credit": RM_V},          # 1 Nov 2026 'the reveal' – B28 body shell at BEML 23 s
}

S_BLR = ("Ministry of Railways (X) 1 Nov 2026 (Minister Ashwini Vaishnaw flags off Bengaluru–Mumbai Vande Bharat Sleeper; connects Andhra "
         "Pradesh, Karnataka and Maharashtra, uncovered parts of North Karnataka) ; Narendra Modi (X) 1 Nov 2026 ; Onmanorama 2 Nov 2026 (27651/27652, "
         "six days a week, 16 coaches, 823 berths, Udyan Express ~22 h, stops Dharmavaram, Anantapur, Guntakal, Raichur, Yadgir, Wadi, Kalaburagi, "
         "Solapur, Pune, Kalyan; regional menu) ; Business Today 4 Nov 2026 (16 h 10 min, nearly six hours faster, 3AC Rs 2,810 vs Rs 1,435 on a "
         "regular express, all classes full with waiting lists)")
S_FIRST = ("PIB 1 Jan 2026 (first Vande Bharat Sleeper Guwahati–Howrah: 16 coaches, about 823 passengers, Kavach, CCTV, automatic doors, "
           "Assamese and Bengali meals) ; PIB 16 Jan 2026 (Saraighat Express ~17 h vs sleeper ~14 h; trials up to 180 km/h on Kota–Nagda) ; "
           "PIB 20 Jan 2026 (PM inaugurated 17 Jan; all berths booked within hours; sold out in under 24 h) ; Narendra Modi (X) 17 Jan 2026 "
           "(flagged off from Malda) ; Business Standard / ThePrint 17 Jan 2026 ; Ministry of Railways (X) 31 Dec 2025 (180 kmph test)")
S_VNS = "Ministry of Railways (X) 31 Oct 2026 (Uttar Pradesh's first Vande Bharat Sleeper, Varanasi–Delhi) ; India TV 29 Oct 2026 (27421/27422, about 760 km, overnight, Kanpur, Prayagraj)"
S_VB = ("PIB 16 Jan 2026 'Vande Bharat Express: Modernising Inter-City Rail Mobility' (first train 15 Feb 2019 New Delhi–Varanasi; 164 services, "
        "274 districts, over 7.5 crore passengers, occupancy 102.01% 2024-25 and 105.03% 2025-26; ICF about 90% localisation; ~800 trainsets by "
        "2030, ~4,500 by 2047) ; PIB Railways Year End Review 28 Dec 2025 (164 Vande Bharat services as of 26 Dec 2025)")
S_KAV = ("Ministry of Railways (X) 4 Mar 2022 (Kavach trial, Lingampally–Vikarabad: loco stopped 380 m short of the loco ahead, Minister on board) ; "
         "PIB 4 Mar 2022 (Kavach trial, Secunderabad) ; PIB Year End Review 28 Dec 2025 (Kavach 4.0 on 738 route km; SIL-4; consequential accidents "
         "171 a year in 2004-14, 31 in 2024-25; safety budget Rs 1,16,470 crore vs Rs 39,463 crore in 2013-14) ; Ministry of Railways (X) 23 Sep 2026 "
         "(Kavach 4.0 Malkajgiri–Kamareddi 108 route km)")
S_CHENAB = ("PIB Year End Review 28 Dec 2025 (Chenab bridge 1,315 m steel arch, 359 m high; 99.2% of broad gauge electrified; 34,428 km of track "
            "since 2014) ; Narendra Modi (X) 6–7 Jun 2025 (inaugurated the Chenab Rail Bridge, 'travelled from the Chenab Rail Bridge to Anji Bridge and thereon to Katra', met the builders) ; PIB 6 Jun 2025")
S_AMRIT = ("PIB Year End Review 28 Dec 2025 (30 Amrit Bharat services, fully non-AC, 12 sleeper + 8 general coaches; Amrit Bharat Station Scheme "
           "1,337 stations, 155 completed) ; Narendra Modi (X) 17 Jan 2026 (several Amrit Bharat services introduced at Malda) ; Ministry of Railways (X) "
           "14 Jan 2026, 1 Mar 2026")
S_HSR = ("IANS 20 Nov 2026 (Vaishnaw: 508 km at full pace; viaduct over 371 km by Sep 2026; 320 km/h, Mumbai–Ahmedabad under two hours; first "
         "service 2027; undersea tunnel under Thane Creek) ; India TV / NHSRCL 21 Nov 2026 (Surat–Bilimora 50 km energised 20 Nov; 12 stations) ; "
         "NHSRCL (X) 21 Nov 2026")
S_B28 = ("Business Today 1 Nov 2026 (B28 by ICF and BEML, Bengaluru, designed for 280 km/h, squeeze test, trials by mid-2027) ; Metro Rail News "
         "1 Nov 2026 (8 cars, 557 seats, 249 km/h operating) ; Ministry of Railways (X) 1 Nov 2026 ('Bharat's first Bullet Train is becoming a reality')")

# Specials v2: cold-open hook, 8 acts with curiosity titles (scene/question → hook), 4 official film breaks, 15–18 min.
CH = [
 ch("RAILWAYS", "Bengaluru, Karnataka", "Six hours stolen back", "Act one. Six hours stolen back.",
    "16 HRS", "Bengaluru to Mumbai overnight", ["Nearly six hours faster", "Flagged off 1 November", "Full, with waiting lists"], S_BLR, [
   ("It is a quarter to eight at night in Bengaluru, and a long white and orange train is waiting at the platform.", "blr_film"),
   ("By lunchtime tomorrow, it will be in Mumbai.", ("blr_film", 20)),
   ("For years, this journey by train took around twenty-two hours.", "q:old indian express train passengers|train,passengers"),
   ("The Vande Bharat Sleeper does it in about sixteen.", ("blr_film", 45)),
   ("Railway Minister Ashwini Vaishnaw flagged it off on the first of November.", "blr_flag"),
   ("Prime Minister Narendra Modi called it a game changer for Bengaluru and Mumbai.", "malda_wave"),
   ("It runs through Raichur, Yadgir and Kalaburagi, parts of North Karnataka that had waited a long time for a fast train.", "blr_map"),
   ("You sleep in a cushioned berth, the doors open by themselves, and dinner can be lemon rice or paneer.", ("blr_film", 60)),
   ("Within days, every class was full, with waiting lists for the next two weeks.", ("blr_flag", 10)),
   ("So how did India go from twenty-two-hour journeys to trains like this?", ("blr_film", 75)),
   ("The answer starts with one train, and one very busy booking window.", "card1"),
 ]),
 film("Bengaluru, Karnataka", "Official film: inside the Vande Bharat Sleeper", "Step inside the new Bengaluru to Mumbai Vande Bharat Sleeper, in this film from the Ministry of Railways.", "blr_film", 0, 75,
      "This official film from the Ministry of Railways shows the inside of the Vande Bharat Sleeper.", S_BLR),
 ch("RAILWAYS", "Malda, West Bengal", "Sold out in a day", "Act two. Sold out in a day.",
    "823", "passengers per sleeper train", ["First run: Howrah–Kamakhya", "Three hours faster", "Tested at 180 km/h"], S_FIRST + " ; " + S_VNS, [
   ("Picture a booking window opening at eight in the morning.", "card2"),
   ("Within a few hours, every berth on the train is gone.", "q:indian railway station passengers platform|station,passengers"),
   ("That happened in January, for India's very first Vande Bharat Sleeper, between Howrah and Kamakhya in Guwahati.", "card1"),
   ("Prime Minister Narendra Modi flagged it off from Malda in West Bengal on the seventeenth of January.", "malda_flag"),
   ("On board, he sat with schoolchildren, who asked him question after question.", "malda_kids"),
   ("The old Saraighat Express takes about seventeen hours on this route.", "q:vande bharat train india moving|vande,bharat"),
   ("The sleeper takes about fourteen.", ("malda_film", 20)),
   ("Each train has sixteen air-conditioned coaches and carries about eight hundred and twenty-three people.", "card2"),
   ("It has CCTV in every coach, an emergency talk-back button to the crew, and local food: Assamese from one end, Bengali from the other.", ("malda_film", 60)),
   ("In tests, it touched one hundred and eighty kilometres an hour.", "test180"),
   ("On the thirty-first of October, Uttar Pradesh got its first sleeper, between Varanasi and Delhi.", "vns_sleeper"),
   ("But the sleeper is the newest member of a much bigger family.", "malda_crowd"),
 ]),
 film("Malda, West Bengal", "Official film: the Prime Minister on board", "On board India's first Vande Bharat Sleeper: the Prime Minister with young passengers at Malda.", "malda_film", 0, 55,
      "This official video shows the Prime Minister with young passengers on the first Vande Bharat Sleeper.", S_FIRST),
 ch("RAILWAYS", "Chennai, Tamil Nadu", "Made in Chennai, full every day", "Act three. Made in Chennai, full every day.",
    "164", "Vande Bharat services", ["7.5 crore+ passengers", "Over 100% occupancy", "About 90% Indian parts"], S_VB, [
   ("Go back to February twenty nineteen.", "q:modern high speed train station india|train,station"),
   ("The first Vande Bharat Express leaves New Delhi for Varanasi.", "q:white blue express train railway station|train,station"),
   ("It is built not abroad, but at the Integral Coach Factory in Chennai.", "q:railway coach factory production line|factory,coach"),
   ("Today about ninety percent of its parts are made in India.", ("blr_film", 30)),
   ("By the end of twenty twenty-five, one hundred and sixty-four Vande Bharat services were running, reaching two hundred and seventy-four districts.", "q:vande bharat express train india|train,india"),
   ("They have carried more than seven and a half crore passengers.", "q:passengers boarding modern train india|passengers,train"),
   ("Here is a surprising number: occupancy above one hundred percent.", "card1"),
   ("On average, more people travel than there are seats, because passengers board and leave at stops along the way.", "q:train passengers seats coach interior|passengers,coach"),
   ("On some routes, journey times fell by up to forty-five percent.", ("blr_film", 50)),
   ("The plan is about eight hundred of these trains by twenty thirty.", "q:train depot rows of trains|train,depot"),
   ("But speed means nothing if a train is not safe.", ("kavach4", 5)),
   ("So the Railways built a shield, and the minister himself rode in the test.", "kavach22"),
 ]),
 ch("RAILWAYS", "Secunderabad, Telangana", "The train that brakes by itself", "Act four. The train that brakes by itself.",
    "380 M", "Kavach stopped the train short", ["Indian-made safety system", "Kavach 4.0 rolling out", "Accidents sharply down"], S_KAV, [
   ("March twenty twenty-two, near Secunderabad.", ("kavach22", 2)),
   ("Two locomotives are on the same track, one running up behind the other.", ("kavach22", 10)),
   ("On one of them, Railway Minister Ashwini Vaishnaw is standing in the driver's cab.", ("kavach22", 20)),
   ("No one touches the brakes.", ("kavach22", 30)),
   ("The engine stops on its own, three hundred and eighty metres before the other one.", ("kavach22", 40)),
   ("That system is called Kavach, which means armour, and it was designed in India.", "kavach4"),
   ("If a driver misses a red signal or goes too fast, Kavach slows the train or stops it.", ("kavach4", 12)),
   ("Its newest version, Kavach four point zero, was working on seven hundred and thirty-eight route kilometres by the end of twenty twenty-five.", ("kavach4", 20)),
   ("In September, another hundred and eight kilometres were added in Telangana.", ("kavach4", 28)),
   ("Between two thousand four and twenty fourteen, India saw about one hundred and seventy-one serious train accidents a year.", "q:railway track signal india|track,signal"),
   ("In twenty twenty-four to twenty-five, there were thirty-one.", "q:railway safety worker track inspection|railway,worker"),
   ("Safer tracks also made it possible to build where no one had dared before.", "chenab_valley"),
 ]),
 film("Secunderabad, Telangana", "Official film: Kavach under test", "Watch the Kavach test from the driver's cab, in this film from the Ministry of Railways.", "kavach22", 0, 58,
      "This official film shows the Kavach safety system stopping a train during a test.", S_KAV),
 ch("RAILWAYS", "Reasi, Jammu and Kashmir", "A bridge above the clouds", "Act five. A bridge above the clouds.",
    "359 M", "Chenab bridge, above the river", ["Higher than the Eiffel Tower", "Kashmir linked by rail", "99% of lines electric"], S_CHENAB, [
   ("Picture a steel arch standing three hundred and fifty-nine metres above a river, in the mountains of Jammu and Kashmir.", "chenab_valley"),
   ("That is taller than the Eiffel Tower.", "chenab_arch"),
   ("This is the Chenab bridge, the highest railway arch bridge in the world.", ("chenab_film", 30)),
   ("On the sixth of June twenty twenty-five, Prime Minister Narendra Modi walked across it with the Tricolour.", "chenab_flag"),
   ("Then he travelled by train from the Chenab bridge to the Anji bridge, and on to Katra.", "chenab_cab"),
   ("He also met the engineers and workers who built it.", "chenab_team"),
   ("Since then, trains have linked the Kashmir valley with the rest of India.", ("chenab_film", 60)),
   ("Away from the mountains, a quieter change happened everywhere else.", "q:electric locomotive overhead wires india|locomotive,electric"),
   ("By the end of twenty twenty-five, about ninety-nine percent of India's broad gauge lines ran on electricity.", "q:railway overhead electric lines|railway,electric"),
   ("Since twenty fourteen, more than thirty-four thousand kilometres of new track have been laid.", "q:railway track laying construction|track,construction"),
   ("Big bridges and fast trains make headlines, but what about the passenger who cannot pay for air-conditioning?", "q:crowded indian train general coach|train,crowd"),
 ]),
 film("Reasi, Jammu and Kashmir", "Official film: opening the Chenab bridge", "Highlights from the opening of the Chenab Rail Bridge, shared by the Prime Minister.", "chenab_film", 0, 75,
      "This official video shows the opening of the Chenab Rail Bridge.", S_CHENAB),
 ch("RAILWAYS", "Across India", "Trains for the many", "Act six. Trains for the many.",
    "1,337", "stations being rebuilt", ["Amrit Bharat: non-AC trains", "Sleeper and general coaches", "155 stations already done"], S_AMRIT, [
   ("Not every family can pay for an air-conditioned berth.", "q:indian family train journey luggage|family,train"),
   ("For them, the Railways built the Amrit Bharat Express.", "malda_crowd"),
   ("It is fully non-AC, with twelve sleeper coaches and eight general coaches.", "q:indian railway sleeper coach interior|sleeper,coach"),
   ("By the end of twenty twenty-five, thirty Amrit Bharat services were running.", "q:indian railway passenger train platform india|indian,railway"),
   ("At Malda, the Prime Minister launched several more on the same day as the first sleeper.", "malda_speech"),
   ("Then there are the stations.", "q:modern railway station building india|station,building"),
   ("Under the Amrit Bharat Station Scheme, one thousand three hundred and thirty-seven stations are being rebuilt, with lifts, better waiting halls and cleaner platforms.", "q:railway station escalator lift passengers|station,escalator"),
   ("By December twenty twenty-five, one hundred and fifty-five of them were finished.", "q:renovated railway station platform india|station,platform"),
   ("And now, the biggest leap of all is being tested in a factory in Bengaluru.", "b28"),
 ]),
 ch("RAILWAYS", "Surat, Gujarat", "Three hundred and twenty: the bullet train", "Act seven. Three hundred and twenty: the bullet train.",
    "320", "km per hour, bullet train", ["Mumbai–Ahmedabad: 508 km", "Under two hours", "First run: 2027"], S_HSR + " ; " + S_B28, [
   ("Mumbai to Ahmedabad by road takes eight or nine hours.", "q:highway traffic india cars|highway,traffic"),
   ("India's first bullet train will do it in under two hours, at three hundred and twenty kilometres an hour.", "hsr_cine"),
   ("The line is five hundred and eight kilometres long, and most of it runs on tall concrete viaducts.", ("hsr_cine", 6)),
   ("By September, more than three hundred and seventy-one kilometres of viaduct were ready.", ("hsr_cine", 3)),
   ("Near Mumbai, it will even run through India's first undersea rail tunnel, under Thane Creek.", ("hsr_progress", 15)),
   ("On the twentieth of November, the first fifty kilometres, between Surat and Bilimora, got live power.", "hsr_power"),
   ("Stations like Surat are almost ready.", ("hsr_cine", 8)),
   ("The first service is planned for twenty twenty-seven.", ("hsr_cine", 10)),
   ("And India is also building its own bullet train.", "b28"),
   ("At a factory in Bengaluru, the B twenty-eight is being made by BEML and the Integral Coach Factory.", ("b28", 8)),
   ("It is designed for two hundred and eighty kilometres an hour, with eight cars and five hundred and fifty-seven seats.", ("b28", 4)),
   ("So what does all this mean for you?", ("hsr_cine", 13)),
 ]),
 ch("RAILWAYS", "India", "What it means for you, and what to watch", "Act eight. What it means for you, and what to watch.",
    "6 HRS", "saved on one night route", ["Faster overnight journeys", "Safer tracks with Kavach", "New stations near you"], S_BLR + " ; " + S_KAV + " ; " + S_AMRIT + " ; " + S_HSR, [
   ("If you travel overnight, you may save a working day on routes like Bengaluru to Mumbai.", ("blr_film", 90)),
   ("If you travel by general coach, the Amrit Bharat trains and rebuilt stations are meant for you.", "q:indian railway station passengers platform crowd|station,passengers"),
   ("If you work in a factory, every train built in Chennai, Bengaluru or Kapurthala means orders and jobs.", "q:indian factory workers welding metal|factory,welding"),
   ("And on every route with Kavach, the chance of a collision falls.", ("kavach4", 30)),
   ("There are real questions too.", "q:railway ticket booking counter queue india|ticket,queue"),
   ("A third AC berth on the new sleeper costs about two thousand eight hundred rupees, nearly double a regular express.", "q:train ticket booking smartphone app|ticket,phone"),
   ("Demand is so high that more sleeper trains are needed fast.", "vns_sleeper"),
   ("Kavach still has to reach tens of thousands of kilometres, and the bullet train must keep to its twenty twenty-seven target.", ("hsr_power", 10)),
   ("Watch for new sleeper routes, the Kavach roll-out and the bullet train's first trial runs.", "hsr_surat"),
   ("Tonight, a train will leave Bengaluru at a quarter to eight.", ("blr_film", 100)),
   ("By lunch tomorrow, its passengers will be in Mumbai, six hours earlier than before.", ("blr_film", 5)),
 ]),
]

if __name__ == "__main__":
    d = feature(7, "rail_revolution", "Sixteen hours to Mumbai: inside India's train revolution", "VNN Special",
            "Twenty-two hours. That is how long many trains from Bengaluru to Mumbai take. Now an Indian-made sleeper train does it overnight, about six hours faster. In this VNN Special: the sleeper train that sold out in hours, the shield that stops a train by itself, and India's first bullet train, taking shape in a factory in Bengaluru.",
            CH, MEDIA, youtube={
                'title': "Vande Bharat Sleeper to Bullet Train: India's Railway Revolution Explained | VNN Special",
                'hook': '6 HOURS FASTER', 'hook2': "INDIA'S TRAIN REVOLUTION",
                'first': "How the Vande Bharat Sleeper cut Bengaluru–Mumbai to 16 hours, why it sold out, how Kavach stops trains by itself, the Chenab bridge, Amrit Bharat trains and stations, and India's first bullet train (B28, Mumbai–Ahmedabad 2027) – Indian Railways explained.",
                'tags': ['Vande Bharat Sleeper', 'Indian Railways', 'Bengaluru Mumbai Vande Bharat Sleeper', 'Vande Bharat Sleeper fare', 'bullet train India', 'Mumbai Ahmedabad bullet train', 'B28 bullet train', 'Kavach', 'Kavach 4.0', 'Chenab bridge', 'Amrit Bharat Express', 'Amrit Bharat station', 'Varanasi Delhi Vande Bharat Sleeper', 'Ashwini Vaishnaw', 'PM Modi railways'],
                'hashtags': ['#VandeBharatSleeper', '#IndianRailways', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'India',
                'trend_signal': "YouTube search 'indian railways' this week: 'Why Indian Railways Is Quietly Removing Generator Cars' 384K/4 d, 'What Indian Railways Actually Changed in Amrit Bharat Coaches' 159K/1 d; 'vande bharat sleeper': Bengaluru–Mumbai journey vlogs 59K/2 d, Delhi–Varanasi sleeper fares; bullet train B28 / Surat–Bilimora energised (Nov 2026)"})
    d["feature"].update(made="4 Dec 2026", facts_as_of="4 Dec 2026")
    json.dump(d, open(__file__.replace("src_7_railways.py", "7_rail_revolution.json"), "w"), ensure_ascii=False, indent=1)
