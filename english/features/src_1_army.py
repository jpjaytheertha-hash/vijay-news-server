"""VNN Special 1 – The Army's new shape: battle groups, Bhairav, drones and the VIJAY roadmap. Facts as of 2 Dec 2026."""
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
MEDIA = {
    # @adgpi = Additional Directorate General of Public Information, Indian Army (official X)
    "seth1": {"image": X.format("HMEDWn1XYAAizj7"), "credit": "Indian Army ADGPI (X) • File photo"},   # 30 Jun 2026 takes over as 31st COAS
    "seth2": {"image": X.format("HMEDWpGW4AARnXZ"), "credit": "Indian Army ADGPI (X) • File photo"},
    "seth3": {"image": X.format("HMIT2ZLaEAAYdBT"), "credit": "Indian Army ADGPI (X) • File photo"},   # 1 Jul 2026 message on assuming office
    "seth4": {"image": X.format("HMIdkdsbcAA_JkT"), "credit": "Indian Army ADGPI (X) • File photo"},
    "bhairav": {"image": V.format("ext_tw_video/2020339425822343168/pu/vid/avc1/1920x1080/bpjUowNQ0MniQKio.mp4"), "credit": "Indian Army ADGPI (X) • File video"},
    "bhairav_long": {"image": V.format("amplify_video/2022988553366724608/vid/avc1/848x478/70K3FwzOsb77Qenh.mp4"), "credit": "Indian Army ADGPI (X) • File video"},
    "abw_vid": {"image": V.format("ext_tw_video/2042768817336811521/pu/vid/avc1/1920x1080/aiw5cwyeeGzXZmOl.mp4"), "credit": "Indian Army ADGPI (X) • File video"},  # 515 Army Base Workshop, additive manufacturing
    "abw_img": {"image": X.format("HFlfT0SakAIc4KM"), "credit": "Indian Army ADGPI (X) • File photo"},
    "heli": {"image": V.format("amplify_video/2104928929689849856/vid/avc1/1920x1080/PrrBsItK_wysHzi9.mp4"), "credit": "Indian Army ADGPI (X) • File video"},   # Sapta Shakti Command helicopters, Sep 2026
    "mitra": {"image": V.format("amplify_video/2126713483098296320/vid/avc1/1920x1080/CPwyCKIvcaH5mdVP.mp4"), "credit": "Indian Army ADGPI (X) • File video"},  # Ex Mitra Shakti 2026
    "innov1": {"image": X.format("HW7ijTvbQAAswnM"), "credit": "Indian Army ADGPI (X) • File photo"},   # VCOAS with indigenous innovators, Chennai, Nov 2026
    "innov2": {"image": X.format("HW7ikx3aYAAhkbz"), "credit": "Indian Army ADGPI (X) • File photo"},
    "logi": {"image": X.format("HMTg4mKbwAAkBHh"), "credit": "Indian Army ADGPI (X) • File photo"},
    "harimau": {"image": V.format("amplify_video/2126182743025623040/vid/avc1/3840x2160/pGQc8OOx-_eqenMr.mp4"), "credit": "Indian Army ADGPI (X) • File video"},   # Ex Harimau Shakti 2026, 4K
    "harimau2": {"image": V.format("amplify_video/2126661756818956288/vid/avc1/1920x1080/nrdDqEHGXvnp9Z-7.mp4"), "credit": "Indian Army ADGPI (X) • File video"},
    "surya": {"image": V.format("amplify_video/2125626657679745024/vid/avc1/1920x1080/eCY7SpldHh-4C1ww.mp4"), "credit": "Indian Army ADGPI (X) • File video"},     # Ex Suryakiran 2026
    "mitra2": {"image": V.format("amplify_video/2124758253372678144/vid/avc1/1920x1080/hCVm8yL0_VF0aTSY.mp4"), "credit": "Indian Army ADGPI (X) • File video"},
    "seth_vid": {"image": V.format("amplify_video/2127381564950745088/vid/avc1/1920x1080/aCTA6aQySPUMsTCJ.mp4"), "credit": "Indian Army ADGPI (X) • File video"},
    "rajnath": {"image": X.format("HYSVrWbbYAAbmMw"), "credit": "Rajnath Singh (X) • File photo"},
}

S_IBG = "ThePrint 13 Jan 2026 (govt approves IBGs, 17 MSC first, ~5,000 troops, 48 h, Major General, 31 GSLs) ; India Sentinels 1 Jul 2026 (five IBGs + FSG, six major generals, 59 Div Panagarh, 23 Div Ranchi) ; Asianet Newsable 1 Jul 2026 ; ThePrint 21 Jul 2026 (GSL dated 1 Jul) ; The Week 2 Jul 2026"
S_MOD = "MoD Annual Report 2025-26 via UNI 15 Sep 2026 (Ashni platoons, 819 drones, 15 Bhairav battalions, 159 of 175 ammunition variants) ; Indian Army ADGPI (X) ; ThePrint 13 Jan 2026 (Shaktibaan, Divyastra, Ashni)"
S_SETH = "PIB Ministry of Defence 30 Jun 2026 'General Dhiraj Seth takes over as the Chief of the Army Staff' ; News On AIR 30 Jun 2026 ; Outlook 30 Jun 2026 (first Armoured Corps chief since 1997) ; Drishti IAS 3 Jul 2026 (VIJAY roadmap letters) ; Indian Army ADGPI (X) 30 Jun / 1 Jul 2026"
S_NET = "Tribune (Army chief: 2026 and 2027 years of networking and data-centricity) ; Asianet Newsable (Army Day eve address) ; Times of Oman/agencies 5 Sep 2026"
S_AGNI = "PIB / News On AIR 4-5 Nov 2026 'Cabinet creates pathway for all Agniveers to be absorbed in Defence Forces' ; Swarajya 4 Nov 2026 (CDS Gen N S Raja Subramani: up to six years) ; GKToday (first batch exits: Navy 21 Nov, IAF 21 Dec, Army 31 Dec 2026) ; Drishti IAS 6 Nov 2026 (about 18,300 Agniveers) ; Punekar News 4 Nov 2026 (25% on merit unchanged; all eligible offered enrolment after extra two years) ; Rajnath Singh (X) 4 Nov 2026"
S_EX = "Indian Army ADGPI (X): Yudh Abhyas 2026 (22nd edition, India-US, 15 Sep 2026), Nomadic Elephant 2026 (18th, India-Mongolia, 21 Sep 2026), Suryakiran 2026 (20th, India-Nepal), Harimau Shakti 2026 (India-Malaysia), Mitra Shakti 2026 (12th, India-Sri Lanka, ended 28 Nov 2026) ; Asianet Newsable (COAS Army Day address: Operation Brahma, Operation Sagar Bandhu)"
S_RUDRA = "ThePrint opinion (COAS announced Rudra brigades on 26 Jul 2025, Kargil Vijay Diwas) ; ThePrint 13 Jan 2026 (Rudra = all-arms brigades, Bhairav battalions) ; MoD Annual Report via UNI 15 Sep 2026"

# Specials v2 (Vijay, 3 Dec 2026 14:16: "very lengthy and boring … make it interesting"): cold-open hook, 7 story
# acts with curiosity titles, each opening on a question and ending on a hook into the next act, official films
# as breaks, 15-18 min.
CH = [
 ch("ARMY", "Eastern Ladakh", "Why weeks became too slow", "Act one. Why weeks became too slow.",
    "2020", "the wake-up call", ["Ladakh stand-off, 2020", "Operation Sindoor, 2025", "Drones changed war"], S_IBG + " ; MoD Annual Report via UNI 15 Sep 2026", [
   ("Picture the summer of twenty twenty, high in eastern Ladakh.", "q:snow mountains ladakh army convoy|mountain,snow"),
   ("Chinese troops have moved forward, and India must rush soldiers, guns and tanks to posts above fourteen thousand feet.", "q:army trucks convoy mountain road|convoy,mountain"),
   ("India's soldiers held the line.", ("harimau", 10)),
   ("But inside the Army, one problem was impossible to ignore.", ("harimau2", 8)),
   ("Its big formations, built over decades, took weeks to gather from different bases and get ready for battle.", "q:army convoy vehicles dusty road|convoy,army"),
   ("Then came Operation Sindoor in May twenty twenty-five, after the terror attack at Pahalgam.", "q:kashmir valley mountains pahalgam|kashmir,mountains"),
   ("That conflict was fought with drones, air defence and electronic warfare, and it was over in days.", "q:military drone flying sky|drone,sky"),
   ("A review afterwards, described in the Defence Ministry's annual report, listed gaps in drones and counter-drone systems.", "rajnath"),
   ("The lesson was blunt.", "q:soldier using drone controller|drone,soldier"),
   ("Modern wars are short and fast, and an army that needs weeks may arrive too late.", ("mitra", 25)),
   ("So the Army decided to rebuild itself, using the soldiers and weapons it already has.", ("heli", 4)),
   ("The answer it came up with fits in a number: forty-eight.", ("harimau", 20)),
 ]),
 ch("ARMY", "Panagarh, West Bengal", "48 hours: the new battle groups", "Act two. Forty-eight hours: the new battle groups.",
    "48 HRS", "from orders to action", ["About 5,000 soldiers each", "Every arm, one commander", "Live since 1 July 2026"], S_IBG, [
   ("Imagine a complete army packed into one team of about five thousand soldiers.", ("harimau", 20)),
   ("Infantry, tanks, artillery, engineers, signals and air defence, all under one Major General.", "q:artillery gun firing exercise|artillery,gun"),
   ("That is an Integrated Battle Group.", ("mitra2", 5)),
   ("Its promise is speed: ready to launch an operation within forty-eight hours of getting orders.", "q:military trucks moving fast road|military,trucks"),
   ("Before, units had to be pulled together from different places when a crisis began.", ("surya", 25)),
   ("Now they live, train and plan together every day.", ("mitra", 35)),
   ("And each group is shaped for its own ground, so a mountain group looks different from a desert group.", "q:mountain terrain army patrol|mountain,patrol"),
   ("The first five groups, with one fire support group of long-range guns and rockets, went live on the first of July, twenty twenty-six.", "seth4"),
   ("They belong to the Seventeen Mountain Strike Corps at Panagarh in West Bengal, the Army's only mountain strike corps, facing China.", "q:himalaya mountains snow peaks|himalaya,mountains"),
   ("This corps is the test run, due to finish by the middle of twenty twenty-seven.", ("heli", 22)),
   ("If it works, Mathura, Bhopal and Ambala are next, with a full rollout planned for twenty twenty-nine.", "q:indian army tanks exercise field|tanks,army"),
   ("Speed is one weapon. Surprise is another.", ("harimau2", 20)),
   ("And for surprise, the Army has built a new kind of soldier.", ("bhairav", 0)),
 ]),
 film("Malaysia", "Official video: Exercise Harimau Shakti", "Here is official video of Indian soldiers on Exercise Harimau Shakti.", "harimau", 0, 37, "This official video shows Indian soldiers on Exercise Harimau Shakti.", "Indian Army ADGPI (X) Exercise Harimau Shakti 2026 ; Indian Army ADGPI (X)"),
 ch("ARMY", "India", "Shadow warriors: who are the Bhairav?", "Act three. Shadow warriors: who are the Bhairav?",
    "15", "Bhairav battalions ordered", ["Light, fast, surprise", "Between infantry and special forces", "Plus Rudra all-arms brigades"], S_MOD + " ; " + S_RUDRA + " ; Indian Army ADGPI (X) #ShadowsAndSteel (Amitabh Bachchan voice, 15 Feb 2026)", [
   ("They strike fast, they disrupt, and they are gone before the enemy can react.", "bhairav"),
   ("These are the Bhairav battalions.", ("bhairav", 8)),
   ("They sit between regular infantry and the special forces: lighter, quicker, and trained for surprise.", ("bhairav_long", 20)),
   ("The Defence Ministry's annual report says orders have gone out for fifteen of them.", "rajnath"),
   ("They are built for hybrid war, where fighting mixes with drones, sabotage and information attacks.", "q:soldier night vision silhouette|soldier,night"),
   ("Their soldiers come from existing battalions and get extra training in commando skills, drones and night fighting.", ("harimau2", 30)),
   ("Alongside them stand the Rudra brigades, announced on Kargil Vijay Diwas in twenty twenty-five.", "q:kargil war memorial drass|kargil,memorial"),
   ("A Rudra brigade puts infantry, tanks and artillery under one commander, so it can move and strike on its own.", "q:armoured vehicles column field|armoured,vehicles"),
   ("Some details of these units stay secret, as you would expect.", "logi"),
   ("But the Army did introduce the Bhairav to the public, in a campaign called Shadows and Steel.", ("bhairav_long", 60)),
   ("Its final film was voiced by Amitabh Bachchan.", ("bhairav_long", 120)),
   ("Watch a part of it now.", ("bhairav_long", 180)),
 ]),
 film("India", "Official film: Bhairav, the shadow warriors", "The Army's own film on the Bhairav battalions, voiced by Amitabh Bachchan.", "bhairav_long", 0, 200, "This is the Army's official film introducing the Bhairav battalions.", "Indian Army ADGPI (X) 15 Feb 2026 #ShadowsAndSteel #Bhairav film (Amitabh Bachchan voice) ; " + S_MOD),
 ch("ARMY", "Bengaluru, Karnataka", "A drone in every battalion", "Act four. A drone in every battalion.",
    "819", "drones made in-house", ["Ashni platoon in every battalion", "91% of ammunition types Indian", "Spares 3D-printed in Bengaluru"], S_MOD + " ; Indian Army ADGPI (X) 11 Apr 2026 (515 Army Base Workshop)", [
   ("Here is a question: what is the most powerful new weapon of the last five years?", "q:military drone flying sky|drone,military"),
   ("Not a missile. A small drone.", "q:fpv drone racing fast|fpv,drone"),
   ("So every infantry battalion is now getting its own drone platoon, called an Ashni platoon.", "q:soldier launching small drone|drone,soldier"),
   ("The artillery has new Shaktibaan regiments and Divyastra batteries that use drones to find targets far away.", "q:artillery howitzer firing field|artillery,howitzer"),
   ("They carry counter-drone systems too, to bring enemy drones down.", "q:anti drone jammer gun soldier|drone,jammer"),
   ("The Defence Ministry says the Army has made eight hundred and nineteen drones in-house, with small and medium Indian companies.", "innov1"),
   ("And it is not just drones.", "q:ammunition factory production line|ammunition,factory"),
   ("One hundred and fifty-nine of one hundred and seventy-five types of ammunition, about ninety-one percent, are now made in India.", "q:indian factory workers manufacturing|factory,workers"),
   ("At the Five One Five Army Base Workshop in Bengaluru, spare parts are now three-dimensionally printed on site, instead of waiting for imports.", "abw_vid"),
   ("The report is honest about the gaps: some advanced drone and counter-drone products still cannot be made here.", "innov2"),
   ("But every order placed in India means work for Indian factories and engineers.", "q:indian engineers working factory|engineers,factory"),
   ("All these changes need someone to drive them.", "abw_img"),
   ("And in the middle of twenty twenty-six, the Army got a new chief with a plan spelt in five letters.", "seth1"),
 ]),
 ch("ARMY", "New Delhi, Delhi", "VIJAY: the new chief's five-letter plan", "Act five. VIJAY: the new chief's five-letter plan.",
    "31st", "Chief of the Army Staff", ["General Dhiraj Seth", "Took over 30 June 2026", "Roadmap spells VIJAY"], S_SETH + " ; " + S_NET, [
   ("On the thirtieth of June, twenty twenty-six, General Dhiraj Seth became the thirty-first Chief of the Army Staff.", "seth1"),
   ("He is the first officer from the Armoured Corps to lead the Army since the nineteen nineties.", "seth2"),
   ("His roadmap has a name every Indian understands: VIJAY, which means victory.", "seth3"),
   ("V is for vigilance, constant readiness on the borders.", "q:soldier guarding border post|soldier,border"),
   ("I is for innovation, bringing in new ideas and technology fast.", "innov2"),
   ("J is for jointness, fighting together with the Navy and the Air Force.", ("heli", 14)),
   ("A is for Atmanirbharta, winning with Indian solutions.", "abw_img"),
   ("And Y is for Yodha First, putting the soldier, the veteran and the war widow first.", ("mitra", 30)),
   ("The Army has also named twenty twenty-six and twenty twenty-seven its years of networking and data.", ("mitra", 20)),
   ("The goal: a drone, a radar and a commander all seeing the same picture at the same moment.", "q:military radar screen operator|radar,screen"),
   ("Because in modern battle, the side that sees first and decides first usually wins.", ("harimau", 40)),
   ("But the decision that touched the most young Indians this year was about something else.", ("mitra2", 10)),
 ]),
 ch("ARMY", "New Delhi, Delhi", "Agniveers: the decision that changed their future", "Act six. Agniveers: the decision that changed their future.",
    "4 + 2", "years: the new pathway", ["Cabinet, 4 November 2026", "Second tour of duty", "Then regular enrolment"], S_AGNI, [
   ("Think of a twenty-two-year-old Agniveer, a few weeks from the end of a four-year term.", ("mitra2", 10)),
   ("Under the original Agnipath plan, only one in four would stay on as regular soldiers.", ("surya", 10)),
   ("The rest would go back to civilian life.", "q:young indian man walking road|young,man"),
   ("On the fourth of November, twenty twenty-six, the Union Cabinet changed that.", "rajnath"),
   ("Agniveers not picked on merit will now be offered two more years, a second tour of duty.", ("harimau2", 12)),
   ("After that, every eligible Agniveer who wants it will be offered enrolment as a regular soldier, if they meet the standards.", ("mitra", 20)),
   ("The Chief of Defence Staff, General N S Raja Subramani, said Agniveers can now serve up to six years.", "logi"),
   ("He called it a win for both sides: the forces keep trained soldiers, and young soldiers gain skills and experience.", ("harimau", 25)),
   ("The timing mattered: the first batch of about eighteen thousand Agniveers was about to finish its four years.", ("surya", 20)),
   ("For thousands of families in small towns and villages, this one decision changes the future.", "q:indian village family home|village,family"),
   ("So what does all of this mean for the rest of us?", ("surya", 30)),
 ]),
 ch("ARMY", "India", "Friends in uniform: training with the world", "Act seven. Friends in uniform: training with the world.",
    "5+", "joint exercises in 2026", ["USA, Mongolia, Nepal", "Malaysia, Sri Lanka", "Disaster help abroad"], S_EX, [
   ("Before we answer that, one more side of the new Army that few people see.", ("mitra", 2)),
   ("This year, Indian soldiers trained shoulder to shoulder with armies from five countries.", ("harimau", 5)),
   ("With the United States, the twenty-second edition of Exercise Yudh Abhyas.", ("mitra2", 5)),
   ("With Mongolia, Nomadic Elephant, and with Nepal, the twentieth edition of Suryakiran.", ("surya", 2)),
   ("With Malaysia, Harimau Shakti, and with Sri Lanka, the twelfth edition of Mitra Shakti, which ended in late November.", "mitra2"),
   ("They practise counter-terror missions, jungle and mountain fighting, and working under one plan.", ("harimau2", 5)),
   ("Every exercise builds trust with neighbours in a region full of security challenges.", ("mitra", 30)),
   ("And when disaster strikes, the same soldiers become rescuers, as in Operation Brahma after the Myanmar earthquake.", "q:disaster relief rescue team rubble|rescue,disaster"),
   ("Here is the Army's own video from Suryakiran with the Nepal Army.", "surya"),
 ]),
 film("Nepal", "Official video: Exercise Suryakiran", "Official video from Exercise Suryakiran with the Nepal Army.", "surya", 0, 37, "This official video shows Exercise Suryakiran with the Nepal Army.", "Indian Army ADGPI (X) Exercise Suryakiran 2026 (20th edition) ; " + S_EX),
 ch("ARMY", "India", "What it means for you", "Act eight. What it means for you, and what to watch.",
    "2029", "full rollout planned", ["Faster border defence", "Orders for Indian firms", "Questions still open"], S_IBG + " ; " + S_MOD + " ; ThePrint opinion 29 Jul 2026 ; Business Standard 'Why 2026 matters' (theatre commands)", [
   ("First, security.", ("surya", 30)),
   ("A force that is ready in two days, not weeks, makes any surprise move on the border far harder.", "q:military convoy moving fast highway|military,convoy"),
   ("Second, jobs.", "q:indian factory engineers machines|factory,engineers"),
   ("Drones, ammunition, spares and software are bought more and more from Indian companies, including start-ups.", "innov1"),
   ("Third, careers, from the Territorial Army, which restarted recruitment in twenty twenty-five, to defence technology and data.", "q:students engineering lab india|students,lab"),
   ("Experts still ask hard questions.", "logi"),
   ("Can the rollout be fast enough, when some other big armies made this change years ago?", "q:military tanks exercise field|tanks,exercise"),
   ("Will joint theatre commands, putting the Army, Navy and Air Force under shared commanders, finally arrive?", ("heli", 26)),
   ("Supporters say testing first in one corps is the smart way to find and fix problems.", "seth4"),
   ("Here is what to watch: the China-front corps by mid twenty twenty-seven, and the full rollout by twenty twenty-nine.", "q:army tanks plains exercise dust|tanks,dust"),
   ("The Army that once needed weeks now aims to move in forty-eight hours.", ("mitra", 44)),
   ("And how well that works will matter to every Indian.", ("harimau2", 40)),
 ]),
]

if __name__ == "__main__":
    feature(1, "army_new_shape", "48 hours: inside the Indian Army's biggest makeover", "VNN Special",
            "Forty-eight hours. That is how fast India's newest army formations must go from orders to action. Not long ago, it took weeks. In this VNN Special: the shadow warriors Amitabh Bachchan introduced, a drone in every battalion, and the decision that changed the future of thousands of young Agniveers.",
            CH, MEDIA, youtube={'title': 'Indian Army Restructuring Explained: Battle Groups, Bhairav, Drones | VNN Special', 'hook': 'THE NEW INDIAN ARMY', 'hook2': 'BATTLE GROUPS • DRONES • BHAIRAV', 'first': "How and why the Indian Army is changing: Integrated Battle Groups on the China front, Rudra brigades, Bhairav commando battalions, drone platoons in every battalion, General Dhiraj Seth's VIJAY roadmap and the new Agniveer pathway.", 'tags': ['Indian Army', 'Integrated Battle Groups', 'IBG', 'Bhairav battalion', 'Rudra brigade', 'Army drones', 'Ashni platoon', 'General Dhiraj Seth', 'VIJAY roadmap', 'Agniveer', 'Agnipath', 'Indian Army reforms 2026', 'defence news India'], 'hashtags': ['#IndianArmy', '#VNNSpecial', '#VNN'], 'playlist': 'VNN Specials'})
