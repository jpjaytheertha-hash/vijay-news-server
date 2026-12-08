"""VNN Special 12 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: NavIC, India's own satellite navigation system – born after Kargil (1999), approved 2006, seven satellites 2013–2016,
named 'NAVIC' by PM Narendra Modi in 2016, crippled by failing imported atomic clocks (2016–2026), the NVS-02 orbit failure
(Jan 2025), standalone positioning lost on 13 Mar 2026 (IRNSS-1F's last clock), and restored on 3 Dec 2026 when NVS-03
(GSLV-F18, launched 30 Oct 2026) was declared operational – four satellites again. What it means for fishermen, vehicles,
trains, timing, phones and the armed forces; the road to 7–8 satellites (NVS-04/05), and the criticism (20 years, cost
rise per CAG, no spare satellite). Facts as of 8 Dec 2026.

Trend signal (8 Dec 2026, YouTube search, this week, sorted by views): 'ISRO के NVS03 ने लॉन्च के 34 दिन बाद ये क्या किया'
(Indilinks) 107K/2 d; 'ISRO का कमाल, शुरू हुआ India का देसी GPS! NVS-03' (Bharat Tak) 44K/3 d; Malayalam 'NVS 03 … നാവിക്
സേവനം ലഭ്യമായി' 31K/2 d; 'Are the days of America's GPS over? ISRO creates history with a 34-day secret mission' (Bangla)
14K/1 d; ISRO rockets the same week: 'India's Biggest Rocket Ever NGLV' 161K/2 d. Bigger this week but not chosen: Delimitation
(already Special 10, ~20M), Gukesh–Sindarov World Championship (3M+ per game stream; Sindarov leads 6–5 with games 12–14 on
8/10/11 Dec – a Special would age every night; make it once the title is decided, 11–12 Dec).

Official voices: ISRO's own launch film (lift-off to separation), ISRO mission control at the moment of separation (ISRO video
via ANI), ISRO Chairman V Narayanan at the post-launch press conference (ISRO feed via News Arena India), ISRO scientists'
celebration (ISRO video via ANI). Quote cards: PM Narendra Modi (2016 naming, 2026 congratulation), Dr Jitendra Singh,
V Narayanan. No stock shots – official photos/videos and VNN graphics only."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
ISRO_P, ISRO_V = "ISRO (X) • File photo", "ISRO (X) • File video"
MODI_P = "Narendra Modi (X) • File photo"
MEDIA = {
    # ISRO, 31 Oct 2026: 'Watch highlights of the journey from lift-off to spacecraft separation' (57.5 s, frames checked):
    # 6 s title card, 9 s vehicle on the pad, 12–15 s ignition, 18 s lift-off, 21–24 s tracking camera, 27–36 s onboard: stage
    # separation, 39 s payload fairing separation, 45–48 s cryogenic stage ignition, 51–55 s NVS-03 separating, 57 s 'accomplished'
    "hl": {"image": V.format("amplify_video/2116354850548224000/vid/avc1/848x478/me3sfb1ggQGg-sF2.mp4"), "credit": ISRO_V},
    # Dr Jitendra Singh (X) 30 Oct 2026: ISRO tracking-camera film of the GSLV-F18 lift-off (58.6 s): 0–3 s rocket lit on the
    # pad, 6–12 s ignition and flames, 15 s smoke, 21–50 s the rocket climbing into the night
    "lift": {"image": V.format("amplify_video/2116238835558559744/vid/avc1/1918x1080/qMzv2efrRRKzoB8d.mp4"), "credit": "Dr Jitendra Singh (X) • ISRO launch video"},
    # ANI (X) 30 Oct 2026 'GSLV-F18/NVS-03 Mission accomplished' (45 s, ISRO feed): 0–6 s animation 'CUS shutoff / NVS-03
    # separation', 9 s mission control applauds, 12–15 s scientists at the consoles, 18–42 s onboard camera: NVS-03 separating
    "mc": {"image": V.format("amplify_video/2116239513941147648/vid/avc1/1024x576/dklSWfMzfr1IQ1Fu.mp4"), "credit": "ANI (X) • ISRO video"},
    # ANI (X) 30 Oct 2026 'ISRO scientists congratulate each other at Satish Dhawan Space Centre' (Video: ISRO, 159 s):
    # 0–24 s officials shake hands at the consoles, 30 s / 66 s / 126 s the gallery of scientists, 102 s wide mission control
    "cele": {"image": V.format("amplify_video/2116240203027480576/vid/avc1/1024x576/pNbqQmTZ2_RvpFv9.mp4"), "credit": "ANI (X) • ISRO video"},
    # ISRO Chairman V Narayanan at the post-launch press conference, Sriharikota, 30 Oct 2026 (40 s; at the podium 3–40 s):
    # 'NavIC constellation is a strategic national asset … real-time tracking of trains, vehicles and shipping vessels'
    "nara": {"image": V.format("amplify_video/2116253151275945984/vid/avc1/1280x720/d3vTMvI4rwx4d1mK.mp4"), "credit": "News Arena India (X) • ISRO press conference video"},
    # ISRO photos, Oct 2026: GSLV-F18 lit on the second launch pad at night (T-30 min), on the pad by day, wide pad view, NVS-03
    "pad_night": {"image": X.format("HV5YvqkaoAAQ4Da"), "credit": ISRO_P},
    "pad_day": {"image": X.format("HVvIDufbQAA0deW"), "credit": ISRO_P},
    "pad_wide": {"image": X.format("HVtejjvaoAATljZ"), "credit": ISRO_P},
    "nvs03": {"image": X.format("HVyujkhaUAA2_mT"), "credit": ISRO_P},
    # ISRO, 29 Jan 2025: GSLV-F15 lifting off with NVS-02 (ISRO's 100th launch from Sriharikota)
    "nvs02a": {"image": X.format("GibJjCBaYAEhpk4"), "credit": "ISRO (X) • NVS-02 launch, file photo"},
    "nvs02b": {"image": X.format("GibJjCIbwAAfK6j"), "credit": "ISRO (X) • NVS-02 launch, file photo"},
    # PM Narendra Modi at ISRO's mission control, Bengaluru, 26 Aug 2023 (his own post 'Memorable moments with India's scientists')
    "modi_isro": {"image": X.format("F4dVLkJakAA5UcQ"), "credit": MODI_P},
    "modi_isro2": {"image": X.format("F4dVJ--a0AAqFN0"), "credit": MODI_P},
    "modi_isro3": {"image": X.format("F4dVWBQbYAEDUx8"), "credit": MODI_P},
    # Kargil: Army Chief at the Kargil War Memorial, Dras (26th Kargil Vijay Diwas, 26 Jul 2025); IAF posters on Kargil
    "dras": {"image": X.format("Gwxp6HobkAAHTOO"), "credit": "Indian Army ADGPI (X) • File photo"},
    "iaf_kargil": {"image": X.format("FYj9UM2akAEdYnj"), "credit": "Indian Air Force (X) • File photo", "textimg": True},
    "kvd": {"image": X.format("E7MkmQmVcAALVm5"), "credit": "Indian Air Force (X) • File photo", "textimg": True},
    # Department of Fisheries, Jan 2025: fishermen at the harbour after transponders were fitted to their boats (PMMSY)
    "fish1": {"image": X.format("GgcL2VhXoAAXDYV"), "credit": "Department of Fisheries (X) • File photo"},
    "fish2": {"image": X.format("GgcL2VhWYAA-J4x"), "credit": "Department of Fisheries (X) • File photo"},
}

def FX(**k): return {"fx": k}

S_NOW = ("ISRO GSLV-F18/NVS-03 mission update 4 Dec 2026 via India Strategic 4 Dec 2026 (NVS-03 placed at 111.75 E, operationalised "
         "3 Dec 2026, atomic clocks working satisfactorily, PNT service restored with four satellites; indigenous atomic clock with "
         "procured clocks; L1 added to L5 and S; coverage ~1,500 km beyond borders; Jitendra Singh welcomed it) ; CPG / TNIE 7 Dec "
         "2026 (Narayanan: four satellites NVS-01, NVS-03 and two first-generation craft; 'at least eight' needed for smartphones) ; "
         "ISRO (X) 30 Oct 2026 (lift-off 23:51 IST, 'Mission Success!') ; Narendra Modi (X) 31 Oct 2026")
S_LAUNCH = ("PIB / ISRO mission page via CPG 7 Dec 2026 (GSLV-F18, 20th GSLV flight, ~50 m, lift-off mass ~420 t, NVS-03 ~2,250 kg, "
            "GTO 170.3 x 38,080 km, four orbit manoeuvres totalling 6,164 s, GSO 35,765 x 36,196 km) ; India Strategic 4 Dec 2026 "
            "(launch 30 Oct 23:51; first manoeuvre 31 Oct; four by 4 Nov) ; The Week / PTI 31 Oct 2026 (Narayanan: satellite flown "
            "with three pyro valves open)")
S_HIST = ("Wikipedia 'NavIC' (refs: Kargil 1999 GPS request denied, pilots used commercial GPS; approved May 2006; Rs 1,420 crore; "
          "IRNSS-1A 1 Jul 2013 … 1G 28 Apr 2016; coverage 1,500 km; SPS 5–10 m over India) ; ThePrint 31 Oct 2026 ('NavIC programme "
          "originated in the aftermath of the Kargil War in 1999') ; narendramodi.in 28 Apr 2016 (PM names the system NAVIC, "
          "dedicates it to fishermen; 'we will determine our own paths powered by our technology')")
S_CLOCK = ("Wikipedia 'NavIC' (three rubidium clocks per IRNSS satellite; IRNSS-1A's three clocks failed, Jan 2017; IRNSS-1H lost "
           "31 Aug 2017, heat shield did not separate; IRNSS-1I 12 Apr 2018; 9 of 21 clocks offline May 2018; one clock run at a "
           "time; RTI Jul 2025 five satellites defunct; NVS-01 29 May 2023 with Indian clock; NVS-02 29 Jan 2025 failed to reach "
           "orbit; IRNSS-1F last clock 13 Mar 2026 -> three satellites) ; PIB via CPG 7 Dec 2026 (NVS-02: oxidiser valves did not "
           "open) ; Swarajya (X) 11 Apr 2026 / Netram Defence (X) 13 Mar 2026 (IRNSS-1F's last clock gave out 13 Mar 2026)")
S_USE = ("PIB 4 Feb 2025 (Ministry of Fisheries, Lok Sabha: transponders on 1,00,000 fishing vessels, Rs 364 crore, free of cost, "
         "two-way emergency messages, alerts near maritime boundaries) ; DD India / IANS 30-31 Jul 2026 (one lakh fishing vessels to "
         "get ISRO-developed transponders) ; Wikipedia 'NavIC' (messaging service – cyclone warnings for fishermen; five satellites "
         "used for one-way messaging; AIS-140 NavIC trackers compulsory on commercial vehicles from 1 Apr 2019; NavIC chipsets "
         "since 2020; dual frequency) ; India Strategic 4 Dec 2026 (SPS for civilians, encrypted RS for authorised users; maritime, "
         "rail, road, timing uses) ; News Arena India (X) 30 Oct 2026 (Narayanan: trains, vehicles, shipping vessels)")
S_NEXT = ("Telangana Today / IANS 30 Oct 2026 (Narayanan: 'to ensure uninterrupted services and highly accurate positioning, we need a "
          "constellation of seven satellites in orbit. Two more satellites are in the final stages of preparation, while approval for "
          "another satellite is in process') ; CPG / TNIE 7 Dec 2026 ('at least eight' for smartphones) ; Wikipedia 'NavIC' (IRNSS-1B "
          "beyond its 10-year life; cryogenic engine for GSLV-F19/NVS-04 identified Nov 2026; CAG: Rs 2,246 crore as of Mar 2017; "
          "future satellites with five clocks; Indian clocks only from NVS-05 subject to performance) ; Hindustan Times (X) 25 Oct "
          "2026 (four functional launch pads by 2029) ; Narendra Modi (X) 31 Oct 2026")

CH = [
 ch("SPACE & SCIENCE", "Sriharikota, Andhra Pradesh", "Nine minutes to midnight", "Act one. Nine minutes to midnight.",
    "4", "satellites: NavIC is back", ["Launched 30 October", "Operational 3 December", "Offline since March"], S_NOW + " ; " + S_LAUNCH, [
   ("Thirtieth of October, Sriharikota, nine minutes before midnight, and a fifty-metre rocket stands lit up on its launch pad.", "pad_night"),
   ("Its name is GSLV-F18, and on its nose sits a satellite that India simply cannot afford to lose.", ("lift", 0)),
   ("At eleven fifty-one, four hundred and twenty tonnes of rocket thunder into the night sky.", FX(type="number", value=420, suffix=" TONNES", label="lift-off mass of GSLV-F18", sub="about 50 metres tall • the 20th flight of the GSLV", kicker="11:51 PM")),
   ("Flames light up the coast for miles as the rocket climbs over the Bay of Bengal.", ("lift", 24)),
   ("On board is NVS-03, a navigation satellite weighing about two thousand two hundred and fifty kilograms.", FX(type="number", value=2250, suffix=" KG", label="NVS-03 navigation satellite", sub="third of the second-generation NavIC series")),
   ("It is the third of a new generation of satellites, built to rescue a system most Indians have never heard of.", "nvs03"),
   ("That system is NavIC, short for Navigation with Indian Constellation, India's own answer to the American GPS.", FX(type="title", kicker="NavIC", text="India's own GPS")),
   ("And on the night of this launch, it was not working.", FX(type="title", kicker="The problem", text="Offline since March")),
   ("For two hundred and sixty-five days, India's own satellites could not give anyone a position fix on their own.", FX(type="number", value=265, suffix=" DAYS", label="without standalone positioning", sub="13 March to 3 December 2026", kicker="Gone dark")),
   ("Three satellites were still sending signals, but you need four to know exactly where you are.", FX(type="versus", title="NavIC, March to December 2026", left=["3", "SATELLITES WORKING"], right=["4", "NEEDED FOR A FIX"], note="three can keep time • four are needed for a position")),
   ("Thirty-four days after this launch, after weeks of engine burns and tests, the new satellite finally went to work.", FX(type="timeline", title="Thirty-four days to bring NavIC back", items=[["30 Oct", "Lift-off, 11:51 PM"], ["31 Oct", "First engine burn"], ["4 Nov", "Geosynchronous orbit"], ["3 Dec", "NVS-03 operational"], ["4 Dec", "ISRO announces it"]], active=4)),
   ("On the third of December, ISRO declared NVS-03 operational, and India's own navigation service was back.", ("mc", 9)),
   ("Prime Minister Narendra Modi had called the launch an important step in strengthening NavIC, India's own satellite navigation system.", "modi_isro"),
   ("This is how that night looked, from the launch pad to the moment the satellite broke free, in the space agency's own pictures.", ("hl", 9)),
 ]),
 film("Sriharikota, Andhra Pradesh", "Lift-off to separation", "ISRO's own film of the GSLV-F18 launch, from the pad to the release of NVS-03.", "hl", 0, 57,
      "This official video shows the GSLV-F18 rocket lifting off and releasing the NVS-03 navigation satellite.", S_LAUNCH, tag="OFFICIAL FILM",
      speaker={"name": "ISRO", "role": "GSLV-F18 / NVS-03 • lift-off and onboard cameras, 30 October 2026"}),
 ch("SPACE & SCIENCE", "Kargil, Ladakh", "The war that started it all", "Act two. The war that started it all.",
    "1999", "Kargil: the lesson", ["Navigation can be denied", "Approved in 2006", "Named NAVIC in 2016"], S_HIST, [
   ("Go back twenty-seven years, to the summer of nineteen ninety-nine, and the icy heights of Kargil.", "dras"),
   ("Indian soldiers were fighting their way up bare, frozen ridges to push intruders off the mountains.", "kvd"),
   ("In a war fought on mountain peaks, knowing your exact position can decide who lives and who wins.", FX(type="title", kicker="Kargil, 1999", text="Position is everything")),
   ("India asked for satellite navigation data over the Kargil sector, and, according to accounts of the war, the request was refused.", "iaf_kargil"),
   ("By many accounts, Air Force pilots flew with ordinary commercial navigation sets fitted inside their cockpits.", "kvd"),
   ("The lesson was simple: a country that borrows its navigation can have it switched off exactly when it matters most.", FX(type="title", kicker="The lesson", text="Never borrow your map")),
   ("In May two thousand and six, the government approved India's own regional navigation satellite system.", FX(type="timeline", title="From Kargil to NavIC", items=[["1999", "Kargil war"], ["2006", "Government approves"], ["2013", "First satellite"], ["2016", "Seventh satellite, named NavIC"], ["2026", "Restored by NVS-03"]], active=2)),
   ("The first budget was one thousand four hundred and twenty crore rupees, for seven satellites and the ground stations to run them.", FX(type="number", value=1420, suffix=" CR", label="rupees: the first budget", sub="approved in 2006 • 7 satellites + ground stations")),
   ("The first satellite flew in July twenty thirteen, and the seventh went up less than three years later.", FX(type="number", value=7, suffix=" SATELLITES", label="launched in under three years", sub="IRNSS-1A, July 2013 to IRNSS-1G, April 2016")),
   ("On the twenty-eighth of April, twenty sixteen, Prime Minister Narendra Modi gave the new system its name.", "modi_isro2"),
   ("We will determine our own paths, powered by our technology.", FX(type="quote", text="We will determine our own paths, powered by our technology.", name="Narendra Modi", role="Prime Minister • naming NavIC, 28 April 2016")),
   ("He called it NAVIC, the word for a sailor, and dedicated it to India's fishermen, who for centuries found their way by the stars.", "fish2"),
   ("Its signals cover all of India and about fifteen hundred kilometres beyond its borders, with an accuracy of a few metres.", FX(type="number", value=1500, suffix=" KM", label="coverage beyond India's borders", sub="plus the whole Indian landmass", kicker="Footprint")),
   ("But deep inside each of those satellites, a tiny clock was quietly ticking towards trouble.", "nvs03"),
 ]),
 ch("SPACE & SCIENCE", "Bengaluru, Karnataka", "The clocks that stopped", "Act three. The clocks that stopped.",
    "9 OF 21", "atomic clocks down by 2018", ["Imported clocks failed", "Satellites lost", "Dark from March 2026"], S_CLOCK, [
   ("Every navigation satellite carries atomic clocks that measure time in billionths of a second.", "nvs03"),
   ("Your phone works out where you are by timing how long signals take to arrive from several satellites at once.", FX(type="title", kicker="How it works", text="Position is timing")),
   ("A radio signal travels about thirty centimetres in a single billionth of a second.", FX(type="number", value=30, suffix=" CM", label="a signal travels in a billionth of a second", sub="why a navigation clock must be perfect", kicker="Speed of light")),
   ("So a clock that slips by just one millionth of a second could put you three hundred metres off course.", FX(type="number", value=300, suffix=" METRES", label="error from a one-millionth-second slip", sub="a clock error becomes a distance error")),
   ("Each first-generation NavIC satellite carried three imported rubidium atomic clocks: one working, and two spares.", FX(type="number", value=21, suffix=" CLOCKS", label="on the seven first satellites", sub="3 per satellite • 1 running, 2 spare", kicker="Imported")),
   ("Then the clocks began to fail, one after another.", FX(type="timeline", title="How NavIC went dark", items=[["2016-17", "IRNSS-1A loses all 3 clocks"], ["2017", "Replacement lost at launch"], ["2018", "9 of 21 clocks down"], ["2025", "NVS-02 stuck in wrong orbit"], ["Mar 2026", "1F's last clock stops"]], active=1)),
   ("By early twenty seventeen, all three clocks on the very first satellite, IRNSS-1A, had stopped.", FX(type="versus", title="IRNSS-1A, the first NavIC satellite", left=["3", "CLOCKS ON BOARD"], right=["0", "WORKING BY 2017"], note="the satellite was kept for one-way messages")),
   ("A replacement was lost in August twenty seventeen, when the rocket's heat shield failed to separate.", FX(type="title", kicker="August 2017", text="Replacement lost")),
   ("Another, IRNSS-1I, reached orbit in April twenty eighteen, but by then nine of the twenty-one clocks in orbit were down.", FX(type="ring", value=43, suffix="%", label="of NavIC's atomic clocks offline", sub="9 of 21 • May 2018", kicker="Failing")),
   ("Engineers began running just one clock at a time to stretch each satellite's life, and started building an Indian clock.", ("cele", 102)),
   ("In May twenty twenty-three, NVS-01, the first of a new generation, flew with an Indian-made rubidium clock on board.", FX(type="title", kicker="May 2023 • NVS-01", text="An Indian atomic clock")),
   ("Then in January twenty twenty-five came the space agency's hundredth launch from Sriharikota, carrying NVS-02.", "nvs02a"),
   ("The rocket did its job, but valves on the satellite refused to open, and it never reached its place in the sky.", "nvs02b"),
   ("On the thirteenth of March this year, the last clock on IRNSS-1F stopped, and India's own positioning service went dark.", FX(type="title", kicker="13 March 2026", text="The last clock stops")),
 ]),
 ch("SPACE & SCIENCE", "Sriharikota, Andhra Pradesh", "One shot to bring it back", "Act four. One shot to bring it back.",
    "6,164 s", "of engine burns to reach orbit", ["Pyro valves flown open", "Indian atomic clock", "New L1 signal"], S_LAUNCH + " ; " + S_NOW, [
   ("ISRO now had one satellite ready, one rocket ready, and no room at all for another mistake.", "pad_wide"),
   ("The engineers went straight back to the valves that had trapped NVS-02 in the wrong orbit.", "nvs03"),
   ("This time, chairman V Narayanan said, the satellite flew with three pyro valves already open, so they could not fail to fire in space.", ("nara", 6)),
   ("The rocket dropped NVS-03 into a long, looping orbit, from one hundred and seventy kilometres up to thirty-eight thousand.", FX(type="versus", title="The orbit GSLV-F18 delivered", left=["170", "KM, LOWEST POINT"], right=["38,080", "KM, HIGHEST POINT"], note="a geosynchronous transfer orbit")),
   ("Then the satellite's own engine took over, firing four times for a total of more than six thousand seconds.", FX(type="number", value=6164, suffix=" SECONDS", label="of engine burns to climb", sub="4 orbit manoeuvres • 31 October to 4 November 2026", kicker="Climbing")),
   ("By the fourth of November, it was circling about thirty-six thousand kilometres up, keeping pace with the turning Earth.", ("hl", 52)),
   ("It was parked in exactly the slot NVS-02 had been meant to fill.", FX(type="title", kicker="Its place in the sky", text="111.75 degrees East")),
   ("Then came a month of tests, checking every signal and every clock on board, one by one.", ("mc", 12)),
   ("This satellite is built to last longer: twelve years of design life, against ten for the first generation.", FX(type="versus", title="Design life", left=["10 YRS", "FIRST GENERATION"], right=["12 YRS", "NVS SERIES"], note="and an Indian atomic clock beside the imported ones")),
   ("It also carries a new signal called L1, the band most phones and watches already listen to.", FX(type="title", kicker="New signal", text="L1: built for phones")),
   ("That makes NavIC far easier to build into the everyday devices in your pocket and on your wrist.", "nvs03"),
   ("On the third of December, the tests were over: the satellite was healthy and its atomic clocks were working.", FX(type="title", kicker="3 December 2026", text="NVS-03 operational")),
   ("But the moment the whole country had waited for came thirty-four days earlier, high above the Earth.", ("mc", 20)),
   ("Here is mission control as the satellite separated from the rocket, followed by the chairman of ISRO.", ("mc", 9)),
 ]),
 film("Sriharikota, Andhra Pradesh", "The moment in mission control", "ISRO mission control as NVS-03 separates from the rocket.", "mc", 0, 45,
      "This official video shows ISRO mission control as the NVS-03 satellite separated from the rocket.", S_LAUNCH, tag="THE MOMENT",
      speaker={"name": "ISRO Mission Control", "role": "Satish Dhawan Space Centre, Sriharikota • 30 October 2026"}),
 film("Sriharikota, Andhra Pradesh", "The chairman, in his own words", "ISRO Chairman V Narayanan on what NavIC means for India.", "nara", 0, 40,
      "This official video shows ISRO Chairman V Narayanan speaking after the launch.", S_NOW + " ; " + S_USE, tag="IN THEIR OWN WORDS",
      speaker={"name": "V Narayanan", "role": "Chairman, ISRO • post-launch press conference, 30 October 2026"}),
 ch("SPACE & SCIENCE", "New Delhi", "Why four is the magic number", "Act five. Why four is the magic number.",
    "4 OF 12", "satellites now give a position", ["Three distances, one clock", "Open and coded services", "No spare satellite"], S_NOW + " ; " + S_USE + " ; " + S_CLOCK, [
   ("So why did one more satellite make such a difference?", FX(type="title", kicker="The question", text="Why four?")),
   ("To find your position, a receiver needs three distances: one each for latitude, longitude and height.", FX(type="versus", title="What a receiver needs", left=["3", "DISTANCES"], right=["4TH", "FOR THE CLOCK"], note="latitude, longitude, height + a fourth satellite to fix the receiver's clock")),
   ("A fourth satellite is needed to correct the cheap, ordinary clock inside the receiver itself.", "nvs03"),
   ("That is why three working satellites meant NavIC could still keep time, but could not tell anyone where they were.", FX(type="versus", title="Three versus four", left=["3", "TIME ONLY"], right=["4", "POSITION + TIME"], note="NavIC, March to December 2026")),
   ("Today the four are NVS-01 and NVS-03 from the new generation, plus two survivors of the first.", FX(type="number", value=4, suffix=" SATELLITES", label="give NavIC positions again", sub="2 new-generation + 2 first-generation", kicker="Back in service")),
   ("Of the twelve navigation satellites India has launched, only those four give a position, while five others still send one-way messages.", FX(type="versus", title="India's navigation satellites", left=["12", "LAUNCHED"], right=["4", "GIVE A POSITION"], note="5 more send one-way messages • 2 never reached their orbit")),
   ("NavIC offers two services: an open one for everyone, and an encrypted one for the armed forces and other authorised users.", FX(type="versus", title="Two services", left=["OPEN", "FOR EVERYONE"], right=["CODED", "ARMED FORCES"], note="Standard Positioning Service • Restricted Service")),
   ("Its open signal is designed to fix a position within about five to ten metres anywhere over India.", FX(type="number", value=10, prefix="5-", suffix=" M", label="designed accuracy over India", sub="about 20 m over the Indian Ocean", kicker="Accuracy")),
   ("Unlike GPS, it uses two frequencies, which lets a receiver measure and correct the delay caused by the atmosphere directly.", FX(type="title", kicker="Two bands", text="L5 plus S band")),
   ("Its signals also work alongside GPS and the European, Russian and Chinese systems, so one device can use them together.", "pad_day"),
   ("But four is the bare minimum, with no spare in orbit.", FX(type="title", kicker="The catch", text="No spare satellite")),
   ("If one more clock fails before the next launch, positioning could go dark all over again.", ("cele", 102)),
   ("Even so, getting back to four has already changed things at sea, on the roads and in the control rooms.", "fish1"),
   ("So who actually uses India's own navigation system today, and for what?", "fish2"),
 ]),
 ch("SPACE & SCIENCE", "Coastal India", "From fishing boats to freight trucks", "Act six. From fishing boats to freight trucks.",
    "1 LAKH", "fishing boats get transponders", ["Cyclone warnings at sea", "Trackers in vehicles", "Coded signal for forces"], S_USE + " ; " + S_HIST, [
   ("Picture a small fishing boat far off the coast, well beyond the reach of any mobile tower.", "fish1"),
   ("NavIC's satellites carry a messaging service that can send warnings to a chosen stretch of sea, like news of an approaching cyclone.", FX(type="title", kicker="From the sky", text="Cyclone warnings at sea")),
   ("That service kept running through the clock failures, because five older satellites were turned into message carriers.", FX(type="number", value=5, suffix=" SATELLITES", label="now carry one-way messages", sub="their navigation clocks have failed", kicker="Second life")),
   ("The government is also fitting one lakh fishing boats with transponders built by ISRO, free of cost to the owners.", FX(type="number", value=1, suffix=" LAKH", label="fishing boats get transponders", sub="free of cost • Rs 364 crore • PM Matsya Sampada Yojana", kicker="At sea")),
   ("They let fishermen send emergency messages from anywhere in India's waters, and warn them before they cross a maritime boundary.", "fish2"),
   ("On land, commercial vehicles have had to carry tracking devices that read NavIC, under rules in force since April twenty nineteen.", FX(type="title", kicker="Since April 2019", text="NavIC in trucks and buses")),
   ("ISRO's chairman names trains, vehicles and ships among the things NavIC helps to track in real time.", ("nara", 20)),
   ("Power grids, telecom networks and banks also run on split-second timing, and NavIC can supply it from Indian satellites.", FX(type="title", kicker="Timing", text="Clocks for the grid")),
   ("Since twenty twenty, some smartphone chips sold in India have been able to read NavIC alongside GPS.", FX(type="title", kicker="In your pocket", text="NavIC-ready chips")),
   ("For the armed forces, the coded signal means a navigation service no foreign government can switch off.", "iaf_kargil"),
   ("Science minister Dr Jitendra Singh called the launch a commitment to sovereign, indigenous navigation.", FX(type="quote", text="… our unwavering commitment to strengthening sovereign indigenous navigation capabilities.", name="Dr Jitendra Singh", role="Minister of State, Department of Space • 30 October 2026")),
   ("The Prime Minister's own words, back in twenty sixteen, were about fishermen who once found their way by the stars, and now by satellite.", "modi_isro3"),
   ("Behind every one of those signals is a team that spent years fighting failing clocks and stuck valves.", ("cele", 6)),
   ("This is what bringing NavIC back looked like inside mission control.", ("cele", 30)),
 ]),
 film("Sriharikota, Andhra Pradesh", "The people who brought it back", "ISRO's scientists celebrate as NVS-03 reaches orbit.", "cele", 0, 60,
      "This official video shows ISRO scientists celebrating at Sriharikota after NVS-03 reached orbit.", S_LAUNCH, tag="OFFICIAL FILM",
      speaker={"name": "ISRO scientists", "role": "Mission control, Sriharikota • after NVS-03 reached orbit"}),
 ch("SPACE & SCIENCE", "Bengaluru, Karnataka", "The road to eight", "Act seven. The road to eight.",
    "8", "satellites needed for phones", ["NVS-04, NVS-05 next", "Seven for full service", "Old satellites ageing"], S_NEXT + " ; " + S_NOW, [
   ("So what happens next, and when will NavIC really be in your pocket?", "nvs03"),
   ("To ensure uninterrupted services and highly accurate positioning, we need a constellation of seven satellites in orbit.", FX(type="quote", text="To ensure uninterrupted services and highly accurate positioning, we need a constellation of seven satellites in orbit.", name="V Narayanan", role="Chairman, ISRO • 30 October 2026")),
   ("For ordinary smartphone users, the chairman has said, at least eight are needed, and today there are four.", FX(type="versus", title="NavIC on your phone", left=["4", "TODAY"], right=["8", "FOR SMARTPHONES"], note="V Narayanan, ISRO chairman")),
   ("Two more satellites, NVS-04 and NVS-05, are in the final stages of preparation, and approval for another is in process.", FX(type="timeline", title="The road to a full NavIC", items=[["Dec 2026", "NVS-03 operational"], ["Next", "NVS-04 on GSLV-F19"], ["Then", "NVS-05"], ["Later", "One more in approval"], ["Goal", "7 to 8 satellites"]], active=2)),
   ("The cryogenic engine for the rocket that will carry NVS-04 has already been picked.", "pad_day"),
   ("Time matters, because the older satellites are ageing, and one has already outlived its ten-year design life.", FX(type="title", kicker="Race against time", text="Ageing satellites")),
   ("The space agency wants future satellites to carry more clocks each, and in time, only Indian-made ones.", "nvs03"),
   ("It is fair to state the criticism too: the system has taken twenty years since approval, and four satellites leave no margin.", FX(type="versus", title="Twenty years", left=["2006", "APPROVED"], right=["2026", "BACK TO FOUR"], note="critics point to delays and the lack of a spare")),
   ("The national auditor found that costs had risen from one thousand four hundred and twenty crore to two thousand two hundred and forty-six crore rupees by twenty seventeen.", FX(type="versus", title="NavIC's cost", left=["1,420", "FIRST BUDGET"], right=["2,246", "CAG, MARCH 2017"], note="crore rupees • extra satellites and launches")),
   ("The answer from the government's side is more launches, with ISRO planning four working launch pads by twenty twenty-nine.", FX(type="number", value=4, suffix=" LAUNCH PADS", label="planned by 2029", sub="ISRO chairman V Narayanan, October 2026", kicker="More launches")),
   ("Prime Minister Narendra Modi congratulated the scientists the morning after the launch.", "modi_isro"),
   ("In his words, the mission marks an important step in strengthening NavIC, India's indigenous satellite navigation system.", FX(type="quote", text="This mission marks an important step in strengthening NavIC, our indigenous satellite navigation system.", name="Narendra Modi", role="Prime Minister • 31 October 2026")),
   ("Twenty-seven years after Kargil, India once again has its own answer to the simplest question of all: where am I?", "dras"),
   ("For now, four satellites hold the line, and the next launch will decide how long they have to hold it alone.", ("hl", 54)),
 ]),
]

if __name__ == "__main__":
    d = feature(12, "navic", "India's own GPS is back: the NavIC story", "VNN Special",
            "For two hundred and sixty-five days this year, India's own navigation satellites could not tell anyone where they were. Then one new satellite brought them back. In this VNN Special: the war that started it all, the clocks that stopped, and what India's own GPS means for you.",
            CH, MEDIA, youtube={
                'title': "NavIC Explained: India's Own GPS Is Back – NVS-03, Kargil & the Clocks That Stopped | VNN Special",
                'hook': "INDIA'S GPS IS BACK", 'hook2': '4 SATELLITES • 265 DAYS DARK',
                'first': "NavIC explained: ISRO's NVS-03 satellite (GSLV-F18) was declared operational on 3 December 2026, restoring India's own GPS – NavIC – to four working satellites after 265 days without standalone positioning. Why it began after Kargil, why its atomic clocks failed, and what it means for you.",
                'tags': ['NavIC', 'NavIC explained', 'India own GPS', 'NVS-03', 'GSLV-F18', 'ISRO NavIC', 'IRNSS', 'NavIC vs GPS', 'NavIC atomic clock', 'ISRO news', 'V Narayanan ISRO', 'Kargil GPS', 'desi GPS', 'NavIC in mobile', 'Indian navigation satellite'],
                'hashtags': ['#NavIC', '#ISRO', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'Education & Science',
                'trend_signal': "YouTube search, this week, by views (8 Dec 2026): 'ISRO के NVS03 ने लॉन्च के 34 दिन बाद ये क्या किया' (Indilinks) 107K/2 d; 'ISRO का कमाल, शुरू हुआ India का देसी GPS! NVS-03' (Bharat Tak) 44K/3 d; Malayalam NVS-03/NavIC 31K/2 d; 'India's Biggest Rocket Ever NGLV' 161K/2 d"})
    d["feature"].update(made="8 Dec 2026", facts_as_of="8 Dec 2026 (NVS-03 operational 3 Dec 2026, announced 4 Dec; four PNT satellites)", look="special-v3")
    json.dump(d, open(__file__.replace("src_12_navic.py", "12_navic.json"), "w"), ensure_ascii=False, indent=1)
