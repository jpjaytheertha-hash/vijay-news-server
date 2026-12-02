"""VNN Special 4 – Census 2027: India's first digital census and why your answers matter. Facts as of 2 Dec 2026
(Phase II under way in Goa, Punjab, UP, non-snow-bound Uttarakhand; rest of India 25 Jan – 28 Feb 2027)."""
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
P = "https://pbs.twimg.com/media/{}?format=png&name=large"
V = "https://video.twimg.com/amplify_video/{}"
MEDIA = {
    "modi1": {"image": X.format("HE00S1nbkAAsbnA"), "credit": "Narendra Modi (X) • File photo"},     # 1 Apr 2026: PM completes self-enumeration
    "modi2": {"image": X.format("HE00UcZbwAAX3rK"), "credit": "Narendra Modi (X) • File photo"},
    "shah_cab": {"image": X.format("G7-o3diagAQsCr-"), "credit": "Amit Shah (X) • File photo", "textimg": True},   # 12 Dec 2025 Cabinet approves budget
    "pib_prep": {"image": P.format("HI0k9KPbEAAc77H"), "credit": "PIB India (X) • File photo", "textimg": True},     # 21 May 2026 world's largest census preparations
    "pib_cards1": {"image": P.format("HE4FK9Fa0AA5DpP"), "credit": "PIB India (X) • File photo", "textimg": True},   # 2 Apr 2026
    "pib_cards2": {"image": P.format("HE4FLhHaAAAmiwX"), "credit": "PIB India (X) • File photo", "textimg": True},
    "pib_cards3": {"image": P.format("HE4FM4GbwAAe48X"), "credit": "PIB India (X) • File photo", "textimg": True},
    "pib_tech": {"image": X.format("G7uhA5pbEAA6D_K"), "credit": "PIB India (X) • File photo", "textimg": True},   # 9 Dec 2025 technological innovations in Census
    "phase2_notif": {"image": X.format("HV5F2QZbkAAti3o"), "credit": "Census India 2027 (X) • File photo", "textimg": True},   # 30 Oct 2026
    "phase2_self": {"image": X.format("HXQMHB4aUAASB_G"), "credit": "PIB India (X) • File photo", "textimg": True},          # 16 Nov 2026
    "phase2_field": {"image": X.format("HYge6UubkAAg6k0"), "credit": "PIB India (X)", "textimg": True},                       # 2 Dec 2026
    "questionnaire1": {"image": X.format("HPqR0noaIAAGk9U"), "credit": "Census India 2027 (X) • File photo", "textimg": True},  # 14 Aug 2026 Phase II questionnaire
    "questionnaire2": {"image": X.format("HPqR2VNaoAAbaaT"), "credit": "Census India 2027 (X) • File photo", "textimg": True},
    "questionnaire3": {"image": X.format("HPqR43VbAAA9qbn"), "credit": "Census India 2027 (X) • File photo", "textimg": True},
    "notif_aug": {"image": X.format("HO0DhrubMAAZrOZ"), "credit": "Census India 2027 (X) • File photo", "textimg": True},
    "film_nation": {"image": V.format("2122591486151917568/vid/avc1/1920x1080/OE-QsFs652CYDS26.mp4"), "credit": "Census India 2027 (X) • File video"},   # 17 Nov 2026
    "film_redfort": {"image": V.format("2088544616241041408/vid/avc1/1920x1080/cMHf-DTgXv8UoSyF.mp4"), "credit": "Census India 2027 (X) • File video"},  # 15 Aug 2026
    "film_selfenum": {"image": V.format("2041098833925664768/vid/avc1/1080x1920/kgwglAbCProBbqpM.mp4"), "credit": "PIB India (X) • File video"},         # 6 Apr 2026
    "pib_explainer": {"image": V.format("2038517383430860800/vid/avc1/1920x1080/z9y_DPm8GC3-U2wa.mp4"), "credit": "PIB India (X) • File video"},         # 30 Mar 2026
}

S_BASE = "PIB backgrounder 25 Apr 2026 'Census 2027: India's first digital enumeration' (CCPA decision 30 Apr 2025 on caste enumeration; optional 15-day self-enumeration) ; News On AIR 1 Apr 2026 (16th Census, 8th since Independence, reference date 1 Mar 2027, outlay over ₹11,718 crore) ; Business Today 26 Feb 2026 / Siasat (₹11,718 crore, caste enumeration) ; Amit Shah (X) 12 Dec 2025"
S_P1 = "PMIndia 1 Apr 2026 (PM completes self-enumeration) ; Narendra Modi (X) 1 Apr 2026 ; News On AIR 10 Apr 2026 (5.72 lakh households) ; News On AIR 22 Apr 2026 (over 26 lakh households) ; Business Today 4 Apr 2026 (16 languages, geo-tagging, SE ID) ; Wikipedia 2027 census (31 house-listing questions) ; Daily Pioneer (Phase 1 completed in 23 states and UTs)"
S_P2 = "PIB (X) 16 Nov 2026 and 2 Dec 2026 (Phase II self-enumeration; PE in Goa, Punjab, UP, non-snow-bound Uttarakhand 1 Dec 2026 – 4 Jan 2027; rest of India 25 Jan – 28 Feb 2027) ; ThePrint/PTI 16 Nov 2026 (revisional round 5–9 Jan 2027) ; National Herald / Civils Daily (reference date 00:00 5 Jan 2027 for four states, 1 Mar 2027 rest, 1 Oct 2026 snow-bound) ; Business Today 17 Nov 2026 (40 questions) ; Census India 2027 (X) 30 Oct 2026 (Phase II notification, all except Manipur)"

CH = [
 ch("CENSUS", "New Delhi, Delhi", "Census 2027: counting every Indian, digitally", "In this VNN Special: Census twenty twenty-seven, India's first digital census, and why your answers matter.",
    "16th", "Census of India", ["First digital census", "First caste count since 1931", "Phase II under way now"], S_BASE + " ; " + S_P2, [
   ("Right now, census teams are going door to door in Uttar Pradesh, Punjab, Goa and Uttarakhand.", "phase2_field"),
   ("In January and February twenty twenty-seven, they will reach every other state and union territory.", "phase2_notif"),
   ("This is Census twenty twenty-seven, the sixteenth census of India and the eighth since Independence.", "pib_cards1"),
   ("For the first time, the data is being collected on mobile phones, and families can even fill in their own details online.", "pib_tech"),
   ("For the first time since nineteen thirty-one, it will also count caste for all communities.", "pib_cards2"),
   ("Prime Minister Narendra Modi was among the first to fill in his own household details online.", "modi1"),
   ("In this special, we explain how the census works, what you will be asked, how your data is protected, and why it matters for every scheme and every constituency.", ("film_nation", 5)),
 ]),
 ch("CENSUS", "India", "Why a census matters", "Why does India need a census at all? Because almost every public decision depends on it.",
    "10 YRS", "usual gap between censuses", ["Last census: 2011", "2021 census delayed by COVID-19", "Basis for schemes and seats"], S_BASE, [
   ("A census counts every person in the country, and records how they live.", "pib_prep"),
   ("Governments use these numbers to decide where to build schools, hospitals, roads and water supply.", "q:indian village school building children|school,village"),
   ("Ration supplies, health programmes and housing schemes are planned using census data.", "q:indian ration shop food grains|ration,grains"),
   ("Seats in Parliament and state assemblies, and seats reserved for Scheduled Castes and Scheduled Tribes, are also based on population counts.", "q:indian parliament building new delhi|parliament,building"),
   ("India's last census was held in twenty eleven.", "q:crowd people indian city street|crowd,street"),
   ("The next one was due in twenty twenty-one, but it was postponed because of the COVID-19 pandemic.", "q:indian city empty street lockdown|street,city"),
   ("That means many plans have been running on numbers that are now fifteen years old.", "pib_cards3"),
   ("Census twenty twenty-seven will finally give India a fresh, detailed picture of itself.", ("film_nation", 15)),
 ]),
 ch("CENSUS", "New Delhi, Delhi", "How the decision was made", "How was the census planned? Here are the key decisions, step by step.",
    "₹11,718 CR", "approved for Census 2027", ["Caste count decided April 2025", "Cabinet approved budget Dec 2025", "Reference date 1 March 2027"], S_BASE, [
   ("A census is a Union subject, carried out under the Census Act of nineteen forty-eight by the Registrar General and Census Commissioner of India, under the Home Ministry.", "pib_explainer"),
   ("On the thirtieth of April, twenty twenty-five, the Cabinet Committee on Political Affairs decided that the next census would also count caste.", "pib_cards2"),
   ("Until twenty eleven, censuses after Independence counted only Scheduled Castes and Scheduled Tribes by name.", "q:indian village people gathering|village,people"),
   ("In December twenty twenty-five, the Union Cabinet approved an outlay of more than eleven thousand seven hundred crore rupees for the exercise.", "shah_cab"),
   ("The government fixed the reference date as midnight of the first of March, twenty twenty-seven, for most of the country.", "pib_cards1"),
   ("The census was planned in two phases: first, listing every house, and then counting every person.", "pib_prep"),
   ("Lakhs of enumerators, many of them government teachers and staff, were trained to use the new mobile app.", "q:indian teacher training classroom tablets|training,tablet"),
   ("Rules were notified state by state, so that local holidays, weather and elections could be taken into account.", "notif_aug"),
 ]),
 film("New Delhi, Delhi", "Official video: Census 2027 explained", "Next, an official briefing on how Census twenty twenty-seven is being conducted, from the Press Information Bureau.", "pib_explainer", 0, 360,
      "This official video explains how Census twenty twenty-seven is being conducted.", "PIB India (X) 30 Mar 2026 ; " + S_BASE),
 ch("CENSUS", "India", "India's first digital census", "What makes Census twenty twenty-seven different? It is India's first digital census.",
    "16", "languages on the self-enumeration portal", ["Mobile app for enumerators", "Online self-enumeration", "Geo-tagged houses on maps"], S_P1 + " ; PIB (X) 9 Dec 2025 (technological innovations)", [
   ("In earlier censuses, enumerators carried thick paper forms from house to house.", "q:paper forms clipboard survey|forms,clipboard"),
   ("This time, they use a mobile app, and the answers go straight to a secure server.", "pib_tech"),
   ("Houses are geo-tagged on digital maps, so no building is missed and none is counted twice.", "q:digital map gps phone screen|map,phone"),
   ("Families also have a new choice: they can fill in their own details online before the enumerator arrives.", "film_selfenum"),
   ("The self-enumeration portal works in sixteen languages.", ("film_selfenum", 20)),
   ("After filling it in, the family gets a self-enumeration ID, which they simply show to the enumerator for verification.", ("film_selfenum", 40)),
   ("Digital collection means fewer errors, faster results and less paper.", "pib_cards3"),
   ("Officials expect the first results to come out much sooner than in past censuses.", ("film_nation", 25)),
 ]),
 film("India", "Official film: a nation, a billion stories", "Here is the official Census twenty twenty-seven film.", "film_nation", 0, 60,
      "This is the official film of Census twenty twenty-seven.", "Census India 2027 (X) 17 Nov 2026 ; " + S_P2),
 ch("CENSUS", "India", "Phase one: listing every house", "Phase one listed every building and household in the country. Here is how it went.",
    "31", "questions in house listing", ["April to September 2026", "Housing, water, power, assets", "PM self-enumerated on day one"], S_P1, [
   ("Phase one, called house listing and housing census, began on the first of April, twenty twenty-six, and ran until September.", "modi2"),
   ("On the very first day, Prime Minister Narendra Modi completed his own self-enumeration and appealed to every Indian to do the same.", "modi1"),
   ("Each state got a fifteen-day window for online self-enumeration, followed by thirty days of house-to-house visits.", "pib_cards1"),
   ("The house-listing form had thirty-one questions.", "pib_cards3"),
   ("They covered the condition of the house, drinking water, toilets, electricity, cooking fuel, and assets such as a phone, a bicycle, a scooter or a car.", "q:indian rural house water tap|house,water"),
   ("Families were also asked about the main cereal they eat, and for a mobile number.", "q:rice wheat grains bowls|rice,wheat"),
   ("Within the first three weeks, more than twenty-six lakh households had filled in their details online.", "pib_tech"),
   ("This phase created the frame for phase two: a complete list of every household to be visited.", "pib_prep"),
 ]),
 ch("CENSUS", "India", "Phase two: counting every person", "Phase two counts every person, with details of their life and work.",
    "40", "questions in population enumeration", ["Age, gender, education, work", "Migration and language", "Caste for every community"], S_P2 + " ; News On AIR 22 Apr 2026 (age, gender, occupation, literacy, caste)", [
   ("Phase two, called population enumeration, records details of every person in every household.", "questionnaire1"),
   ("The form has forty notified questions.", "questionnaire2"),
   ("They include name, age, gender, marital status, education, occupation and where a person was born.", "questionnaire3"),
   ("There are questions on migration, such as whether a person moved from another place and why.", "q:indian railway station passengers luggage|railway,passengers"),
   ("Questions on mother tongue and other languages help map India's rich language diversity.", "q:indian people diversity group smiling|people,group"),
   ("And for the first time since nineteen thirty-one, the census records caste for every community.", "pib_cards2"),
   ("As in phase one, families can first fill in the details online and then show their ID to the enumerator.", "phase2_self"),
   ("The enumerator still visits every home, so no one is left out.", "q:surveyor visiting rural house india|survey,house"),
 ]),
 ch("CENSUS", "Uttar Pradesh", "Under way now: four states go first", "Phase two is already under way in four states. Here is the schedule.",
    "1 DEC – 4 JAN", "counting in UP, Punjab, Goa, Uttarakhand", ["Self-enumeration was 16–30 Nov", "Revisional round 5–9 January", "Reference date: 5 January 2027"], S_P2, [
   ("Population counting began on the first of December, twenty twenty-six, in Uttar Pradesh, Punjab, Goa and the non-snow-bound areas of Uttarakhand.", "phase2_field"),
   ("These four states were taken up first because the terms of their assemblies end by May twenty twenty-seven, and elections are due.", "phase2_notif"),
   ("People there could fill in their details online from the sixteenth to the thirtieth of November.", "phase2_self"),
   ("House-to-house counting runs until the fourth of January, twenty twenty-seven, followed by a revisional round from the fifth to the ninth of January.", ("film_nation", 20)),
   ("For these states, the census counts everyone as they were at midnight on the fifth of January.", "pib_cards1"),
   ("Ladakh and snow-bound areas of Jammu and Kashmir, Himachal Pradesh and Uttarakhand were counted earlier, in September twenty twenty-six, before the winter snow.", "pib_cards3"),
   ("Uttar Pradesh alone has more people than most countries, so this is a huge exercise.", "q:lucknow city aerial view|lucknow,city"),
 ]),
 ch("CENSUS", "India", "The rest of India: January and February", "For the rest of India, counting will take place in January and February twenty twenty-seven.",
    "25 JAN – 28 FEB", "counting across most of India", ["Reference date 1 March 2027", "Self-enumeration before visits", "Manipur's schedule notified separately"], S_P2, [
   ("In all remaining states and union territories, population enumeration will run from the twenty-fifth of January to the twenty-eighth of February, twenty twenty-seven.", "phase2_field"),
   ("A self-enumeration window will open before the house visits in each area.", "film_selfenum"),
   ("For these areas, the reference moment is midnight on the first of March, twenty twenty-seven.", "pib_cards1"),
   ("This means people are counted where they normally live on that date.", "q:indian family home living room|family,home"),
   ("The government issued notifications for phase two for all states and union territories except Manipur, whose schedule is being handled separately.", "phase2_notif"),
   ("Watch for announcements from your state's census directorate about the exact dates in your district.", "notif_aug"),
   ("If you are travelling during the counting period, you can still be counted at your usual home.", "q:indian family travelling train|travel,train"),
 ]),
 film("India", "Official video: how to self-enumerate", "Here is the official guide on how to self-enumerate, from the Press Information Bureau.", "film_selfenum", 0, 109,
      "This official video explains how to fill in census details online.", "PIB India (X) 6 Apr 2026 ; " + S_P1),
 ch("CENSUS", "India", "Is my data safe?", "Many people ask: is my census data safe? The law gives a clear answer.",
    "SECRET", "census records are confidential", ["Protected under the Census Act", "Not used against individuals", "Share only on official visits or portal"], S_BASE + " ; Census Act 1948 (confidentiality of individual records)", [
   ("Census information about any individual is confidential under the Census Act.", "pib_explainer"),
   ("It cannot be used as evidence in court, and it is not shared for tax or police purposes.", "q:padlock data security computer|security,data"),
   ("The data is published only as totals for villages, towns, districts and states, never as one person's details.", "pib_cards3"),
   ("The digital system uses secure servers run by the government.", "pib_tech"),
   ("Enumerators carry official identity cards, and you can ask to see them.", "q:government employee id card badge|id,card"),
   ("Be careful of fraud: census staff will never ask for bank details, OTPs or money.", "q:phone fraud warning scam call|scam,phone"),
   ("Self-enumeration should be done only on the official census portal.", "phase2_self"),
 ]),
 ch("CENSUS", "India", "Counting caste: what it means", "Census twenty twenty-seven will count caste for every community. Here is what that means.",
    "1931", "last full caste count", ["Decided by the Cabinet in April 2025", "Collected in Phase II", "Data for better-targeted welfare"], S_BASE, [
   ("The last census to record caste for all communities was in nineteen thirty-one, during British rule.", "pib_cards2"),
   ("After Independence, censuses counted only Scheduled Castes and Scheduled Tribes by name.", "q:indian rural people village crowd|village,crowd"),
   ("In April twenty twenty-five, the government decided that Census twenty twenty-seven would count caste for everyone.", "pib_explainer"),
   ("Caste details are collected digitally during phase two, along with other personal details.", "questionnaire1"),
   ("Supporters say accurate numbers will help design welfare schemes, scholarships and reservations more fairly.", "q:indian students scholarship classroom|students,classroom"),
   ("The government has said the data will be collected in a transparent and scientific way.", "pib_cards1"),
   ("It will be the first complete count in nearly a century.", ("film_nation", 35)),
 ]),
 film("New Delhi, Delhi", "Official video: the census from the Red Fort", "From the Census India handle, the Prime Minister's Independence Day message on the census.", "film_redfort", 0, 159,
      "This official video carries the Prime Minister's Independence Day message on the census.", "Census India 2027 (X) 15 Aug 2026 ; Narendra Modi (X)"),
 ch("CENSUS", "India", "What it means for you", "What does the census mean for you and your family? More than you may think.",
    "EVERY", "scheme depends on it", ["Better targeting of schemes", "New schools, hospitals, transport", "Fair representation"], S_BASE + " ; " + S_P2, [
   ("For you, the census decides where the next school, health centre, bus route or water line will come.", "q:new school building india children|school,building"),
   ("Food security, housing and pension schemes use census numbers to estimate who needs help.", "q:indian elderly pension village|elderly,village"),
   ("Fresh data on migration helps cities plan for workers who move in search of jobs.", "q:indian construction workers city|workers,city"),
   ("Data on languages helps decide where to print books and teach in local languages.", "q:indian children reading books|children,books"),
   ("Population numbers are also the basis for the next redrawing of constituencies for Parliament and assemblies.", "q:indian parliament building new delhi|parliament,building"),
   ("So when the enumerator comes, or when you fill the form online, your answers help shape your own neighbourhood.", "film_selfenum"),
 ]),
 ch("CENSUS", "India", "The strategy: data for a developed India", "What is the larger strategy? Better data for faster, fairer decisions.",
    "2047", "Viksit Bharat goal", ["Real-time digital data", "Evidence-based policy", "Faster results"], S_BASE + " ; PIB backgrounder 25 Apr 2026 (evidence-based policymaking)", [
   ("The government calls Census twenty twenty-seven the foundation for evidence-based policymaking.", "pib_prep"),
   ("Digital collection means results can be cleaned and released faster, while the data is still fresh.", "pib_tech"),
   ("Geo-tagged house data can be matched with maps of roads, schools and hospitals, to show exactly where gaps remain.", "q:city map planning urban aerial|map,city"),
   ("This fits the larger goal of a developed India, or Viksit Bharat, by twenty forty-seven.", "pib_cards3"),
   ("Good data also helps states and districts compete on real results, not guesses.", "q:indian officials meeting data presentation|meeting,presentation"),
   ("In short, counting India accurately is the first step to planning India well.", ("film_nation", 45)),
 ]),
 ch("CENSUS", "India", "Recap: Census 2027 in one minute", "Here is a one-minute recap of Census twenty twenty-seven.",
    "RECAP", "key points", ["First digital census", "Caste counted for all", "Most of India: 25 Jan – 28 Feb 2027"], S_BASE + " ; " + S_P2, [
   ("Let us recap.", "pib_cards1"),
   ("Census twenty twenty-seven is India's sixteenth census, and its first digital one, with data collected on mobile phones and online.", "pib_tech"),
   ("It counts caste for every community for the first time since nineteen thirty-one.", "pib_cards2"),
   ("Phase one listed every house between April and September twenty twenty-six, and the Prime Minister was among the first to self-enumerate.", "modi1"),
   ("Phase two, counting every person, is under way in Uttar Pradesh, Punjab, Goa and Uttarakhand until the fourth of January.", "phase2_field"),
   ("The rest of India will be counted from the twenty-fifth of January to the twenty-eighth of February, twenty twenty-seven.", "phase2_notif"),
   ("Your individual answers are confidential by law, and only totals are published.", "pib_explainer"),
   ("The numbers will guide schools, hospitals, schemes and seats for years to come, so make sure your family is counted.", ("film_nation", 50)),
 ]),
 ch("CENSUS", "India", "Your checklist for census day", "Finally, here is a simple checklist for when the census reaches your home.",
    "✔", "be ready", ["Keep family details ready", "Use only the official portal", "Note your self-enumeration ID"], S_P1 + " ; " + S_P2, [
   ("Keep basic details of every family member ready: names, dates of birth, education and work.", "q:family documents table home|documents,family"),
   ("If you fill the form online, use only the official census portal, and note down your self-enumeration ID.", "phase2_self"),
   ("When the enumerator visits, check their identity card and share your ID or answer their questions.", "q:enumerator visiting house survey india|survey,visit"),
   ("Make sure no one is left out: newborn babies, elderly parents and members working away from home for a short time.", "q:indian joint family portrait|family,portrait"),
   ("Never pay anyone or share bank details in the name of the census.", "q:warning scam phone message|scam,warning"),
   ("For official updates, follow the Census India handle and the Press Information Bureau.", "phase2_field"),
   ("Be counted, and help India plan its future.", ("film_nation", 55)),
 ]),
]

if __name__ == "__main__":
    feature(4, "census_2027", "Census 2027: India's first digital census", "VNN Special",
            "Hello and welcome to VNN English. This is a VNN Special. In the next thirty minutes, we explain Census twenty twenty-seven, India's first digital census, how it was planned, what you will be asked, and why your answers matter.",
            CH, MEDIA, youtube={'title': 'Census 2027 Explained: Dates, Questions, Caste Count & Self-Enumeration | VNN Special', 'hook': 'CENSUS 2027: YOUR GUIDE', 'hook2': 'DATES • QUESTIONS • SELF-ENUMERATION', 'first': "Everything about Census 2027, India's first digital census: Phase 2 dates (UP, Punjab, Goa, Uttarakhand now; rest of India 25 Jan – 28 Feb 2027), the 40 questions, caste enumeration, how to self-enumerate online, and how your data is protected.", 'tags': ['Census 2027', 'Census 2027 dates', 'self enumeration census', 'caste census', 'digital census India', 'census questions', 'population enumeration', 'census India', 'Census 2027 phase 2', 'house listing'], 'hashtags': ['#Census2027', '#CensusIndia', '#VNNSpecial'], 'playlist': 'VNN Specials'})
