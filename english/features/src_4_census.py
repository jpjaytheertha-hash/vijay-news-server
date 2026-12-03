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

# Specials v2 (Vijay, 3 Dec 2026 14:16: "very lengthy and boring … make it interesting"): cold-open hook, 7 story
# acts with curiosity titles and hooks between them, official films as breaks, 15-18 min.
CH = [
 ch("CENSUS", "India", "Fifteen years on old numbers", "Act one. Fifteen years on old numbers.",
    "2011", "India's last census", ["2021 census delayed by COVID", "Schemes run on old data", "Seats depend on the count"], S_BASE, [
   ("Think about the last time someone came to your door to count your family.", "q:indian family home living room|family,home"),
   ("For most Indians, that was twenty eleven.", "q:crowd people indian city street|crowd,street"),
   ("The next census was due in twenty twenty-one, but the COVID pandemic stopped it.", "q:indian city empty street lockdown|street,city"),
   ("Since then, India has changed enormously: new towns, new jobs, millions of people moving to cities.", "q:indian construction workers city|workers,city"),
   ("Yet many plans still run on numbers that are fifteen years old.", "pib_cards3"),
   ("Census figures decide where the next school, hospital, road and water line will come.", "q:indian village school building children|school,village"),
   ("They guide ration supplies, health programmes and housing schemes.", "q:indian ration shop food grains|ration,grains"),
   ("Even seats in Parliament and the assemblies, and seats reserved for Scheduled Castes and Scheduled Tribes, depend on them.", "q:indian parliament building new delhi|parliament,building"),
   ("Census twenty twenty-seven, the sixteenth census of India and the eighth since Independence, will finally replace those old numbers.", "pib_cards1"),
   ("More than eleven thousand seven hundred crore rupees have been set aside for it.", "shah_cab"),
   ("And it will ask one question no census has asked of every Indian in almost a hundred years.", "pib_cards2"),
 ]),
 ch("CENSUS", "India", "The question not asked since 1931", "Act two. The question not asked since nineteen thirty-one.",
    "1931", "last full caste count", ["Decided April 2025", "Every community counted", "Asked in phase two"], S_BASE, [
   ("The last time India counted the caste of every community, it was nineteen thirty-one, under British rule.", "pib_cards2"),
   ("After Independence, censuses recorded only Scheduled Castes and Scheduled Tribes by name.", "q:indian rural people village crowd|village,crowd"),
   ("On the thirtieth of April, twenty twenty-five, the Cabinet Committee on Political Affairs decided that would change.", "pib_explainer"),
   ("Census twenty twenty-seven will record caste for everyone.", "questionnaire1"),
   ("Supporters say real numbers will help design welfare schemes, scholarships and reservations more fairly.", "q:indian students scholarship classroom|students,classroom"),
   ("The government says the data will be collected in a transparent and scientific way.", "pib_cards1"),
   ("Here is how the Press Information Bureau explains the whole exercise.", ("pib_explainer", 5)),
 ]),
 film("New Delhi, Delhi", "Official video: Census 2027 explained", "An official briefing on Census twenty twenty-seven, from the Press Information Bureau.", "pib_explainer", 0, 240,
      "This official video explains how Census twenty twenty-seven is being conducted.", "PIB India (X) 30 Mar 2026 ; " + S_BASE),
 ch("CENSUS", "India", "A census on your phone", "Act three. A census on your phone.",
    "16", "languages on the portal", ["Enumerators use an app", "Fill in your own details", "Every house geo-tagged"], S_P1 + " ; PIB (X) 9 Dec 2025 (technological innovations)", [
   ("Forget the thick paper forms of past censuses.", "q:paper forms clipboard survey|forms,clipboard"),
   ("This time, enumerators carry a mobile app, and answers go straight to a secure government server.", "pib_tech"),
   ("Every house is geo-tagged on a digital map, so none is missed and none is counted twice.", "q:digital map gps phone screen|map,phone"),
   ("And here is the part most people do not know: you can count yourself.", "film_selfenum"),
   ("Before the enumerator arrives, your family can fill in its own details online, in any of sixteen languages.", ("film_selfenum", 20)),
   ("You get a self-enumeration ID, and you simply show it when the enumerator visits.", ("film_selfenum", 40)),
   ("On the very first day, Prime Minister Narendra Modi filled in his own household details online, and asked every Indian to do the same.", "modi1"),
   ("Within three weeks, more than twenty-six lakh households had followed.", "pib_tech"),
   ("Digital means fewer errors and faster results.", "pib_cards3"),
   ("So what exactly will you be asked?", "questionnaire1"),
 ]),
 ch("CENSUS", "India", "Forty questions at your door", "Act four. Forty questions at your door.",
    "31 + 40", "questions in two phases", ["House: water, toilet, power", "People: age, education, work", "Migration and language"], S_P1 + " ; " + S_P2, [
   ("The census comes in two rounds.", "pib_prep"),
   ("Round one, between April and September twenty twenty-six, listed every house, with thirty-one questions.", "modi2"),
   ("Is the roof strong? Is there drinking water, a toilet, electricity? What fuel do you cook with?", "q:indian rural house water tap|house,water"),
   ("Do you own a phone, a bicycle, a scooter or a car? Even: what is the main cereal you eat?", "q:rice wheat grains bowls|rice,wheat"),
   ("Round two counts every person, with forty questions.", "questionnaire2"),
   ("Name, age, gender, marital status, education, occupation, and where you were born.", "questionnaire3"),
   ("Did you move here from somewhere else, and why?", "q:indian railway station passengers luggage|railway,passengers"),
   ("Which languages do you speak, starting with your mother tongue?", "q:indian people diversity group smiling|people,group"),
   ("And your caste, for every community.", "pib_cards2"),
   ("Round two has already begun in some parts of India.", "phase2_field"),
   ("So when does it reach you?", "phase2_notif"),
 ]),
 ch("CENSUS", "Uttar Pradesh", "Who goes first, and when it's your turn", "Act five. Who goes first, and when it's your turn.",
    "25 JAN", "counting starts in most states", ["UP, Punjab, Goa, Uttarakhand first", "Rest: 25 Jan – 28 Feb 2027", "Reference: 1 March 2027"], S_P2, [
   ("Four states went first: Uttar Pradesh, Punjab, Goa, and the non-snow-bound parts of Uttarakhand.", "phase2_field"),
   ("Why them? Their assembly terms end by May twenty twenty-seven, and elections are due.", "phase2_notif"),
   ("There, counting began on the first of December, twenty twenty-six, and runs to the fourth of January.", ("film_nation", 20)),
   ("Uttar Pradesh alone has more people than most countries.", "q:lucknow city aerial view|lucknow,city"),
   ("Ladakh and the snow-bound areas of the hills were counted back in September, before the winter snow.", "pib_cards3"),
   ("For everyone else, counting runs from the twenty-fifth of January to the twenty-eighth of February, twenty twenty-seven.", "phase2_notif"),
   ("A self-enumeration window opens before the visits in each area.", "phase2_self"),
   ("You will be counted where you normally live, as on midnight of the first of March, twenty twenty-seven.", "pib_cards1"),
   ("Travelling then? You can still be counted at your usual home.", "q:indian family travelling train|travel,train"),
   ("Watch your state's census directorate for the exact dates in your district.", "notif_aug"),
   ("Which brings us to the question almost everyone asks.", "pib_explainer"),
 ]),
 film("India", "Official video: how to self-enumerate", "First, the official guide on how to fill in your details online.", "film_selfenum", 0, 109,
      "This official video explains how to fill in census details online.", "PIB India (X) 6 Apr 2026 ; " + S_P1),
 ch("CENSUS", "India", "Is my data safe? The law, and the scams", "Act six. Is my data safe? The law, and the scams.",
    "SECRET", "your census answers", ["Confidential by law", "Only totals published", "No OTP, no money, ever"], S_BASE + " ; Census Act 1948 (confidentiality of individual records)", [
   ("Is my census data safe? Under the Census Act, your individual answers are confidential.", "pib_explainer"),
   ("They cannot be used as evidence in court, and they are not shared for tax or police purposes.", "q:padlock data security computer|security,data"),
   ("Only totals are published, for villages, towns, districts and states, never one person's details.", "pib_cards3"),
   ("But scammers love a big government exercise.", "q:phone fraud warning scam call|scam,phone"),
   ("So remember this: census staff will never ask for bank details, an OTP or money.", "q:warning scam phone message|scam,warning"),
   ("Real enumerators carry official identity cards, and you can ask to see them.", "q:government employee id card badge|id,card"),
   ("And fill in your details online only on the official census portal.", "phase2_self"),
   ("Here is the Prime Minister's message on the census, from the Red Fort.", ("film_redfort", 0)),
 ]),
 film("New Delhi, Delhi", "Official video: the census from the Red Fort", "The Prime Minister's Independence Day message on the census.", "film_redfort", 0, 120,
      "This official video carries the Prime Minister's Independence Day message on the census.", "Census India 2027 (X) 15 Aug 2026 ; Narendra Modi (X)"),
 ch("CENSUS", "India", "Why your answer shapes your street", "Act seven. Why your answer shapes your street.",
    "2047", "Viksit Bharat goal", ["Schools, clinics, bus routes", "Keep family details ready", "Count everyone at home"], S_BASE + " ; " + S_P2 + " ; PIB backgrounder 25 Apr 2026 (evidence-based policymaking)", [
   ("Here is why this matters to you.", "q:new school building india children|school,building"),
   ("Your answers help decide where the next school, health centre, bus route or water line goes in your area.", "q:city map planning urban aerial|map,city"),
   ("Migration data helps cities plan for workers who move in search of jobs.", "q:indian construction workers city|workers,city"),
   ("Language data decides where books are printed and children are taught in their own tongue.", "q:indian children reading books|children,books"),
   ("The government calls it the foundation for a developed India, Viksit Bharat, by twenty forty-seven.", "pib_prep"),
   ("So when your turn comes, keep it simple.", "q:family documents table home|documents,family"),
   ("Keep names, dates of birth, education and work of every family member ready.", "phase2_self"),
   ("Do not leave anyone out: the newborn baby, the elderly parent, the son working away for a few months.", "q:indian joint family portrait|family,portrait"),
   ("For updates, follow the Census India handle and the Press Information Bureau.", "phase2_field"),
   ("Fifteen years after the last count, India is about to see itself clearly again.", ("film_nation", 45)),
   ("Make sure your family is in the picture.", ("film_nation", 55)),
 ]),
]

if __name__ == "__main__":
    feature(4, "census_2027", "Census 2027: the 40 questions coming to your door", "VNN Special",
            "Fifteen years. That is how long India has planned schools, hospitals and ration supplies with numbers from twenty eleven. Now that is about to change. In this VNN Special: the question the census has not asked since nineteen thirty-one, the forty questions coming to your door, and how to make sure no one in your family is left out.",
            CH, MEDIA, youtube={'title': 'Census 2027 Explained: Dates, Questions, Caste Count & Self-Enumeration | VNN Special', 'hook': 'CENSUS 2027: YOUR GUIDE', 'hook2': 'DATES • QUESTIONS • SELF-ENUMERATION', 'first': "Everything about Census 2027, India's first digital census: Phase 2 dates (UP, Punjab, Goa, Uttarakhand now; rest of India 25 Jan – 28 Feb 2027), the 40 questions, caste enumeration, how to self-enumerate online, and how your data is protected.", 'tags': ['Census 2027', 'Census 2027 dates', 'self enumeration census', 'caste census', 'digital census India', 'census questions', 'population enumeration', 'census India', 'Census 2027 phase 2', 'house listing'], 'hashtags': ['#Census2027', '#CensusIndia', '#VNNSpecial'], 'playlist': 'VNN Specials'})
