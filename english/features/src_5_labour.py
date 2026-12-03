"""VNN Special 5 – Four Labour Codes: what changed for India's workers. Facts as of 2 Dec 2026."""
from _lib import ch, feature, film

V = "https://video.twimg.com/amplify_video/{}"
L = "Ministry of Labour & Employment (X) • File video"
MEDIA = {
    "atma1": {"image": V.format("2021845896154185728/vid/avc1/1280x720/OD0DSX2875G6glZ5.mp4"), "credit": L, "textimg": True},
    "wages": {"image": V.format("2044276527014260737/vid/avc1/1280x720/pPmhFOlaEHifTmP7.mp4"), "credit": L, "textimg": True},
    "social": {"image": V.format("2008873898889433088/vid/avc1/720x1280/5_unW0nwG7hkVf6H.mp4"), "credit": L, "textimg": True},
    "it": {"image": V.format("1994404843331719168/vid/avc1/1280x720/UtWC7vm33oHZGp5c.mp4"), "credit": L, "textimg": True},
    "fair": {"image": V.format("2030141928407506944/vid/avc1/720x1280/p57AmIlgIyAubtgs.mp4"), "credit": L, "textimg": True},
    "gig": {"image": V.format("2046067983429361664/vid/avc1/720x1280/L6KS50r65OVCfwBQ.mp4"), "credit": L, "textimg": True},
    "impl": {"image": V.format("2005868182255591424/vid/avc1/1280x720/i-7oHvNqUUDaZrz-.mp4"), "credit": L, "textimg": True},
    "atma2": {"image": V.format("2008412839485337606/vid/avc1/1280x720/UpjB-eAAS_6c3Fwe.mp4"), "credit": L, "textimg": True},
    "equalpay": {"image": V.format("2030221605251805184/vid/avc1/1280x720/MusIyu1HqZiUNd1V.mp4"), "credit": L, "textimg": True},
    "bocw": {"image": V.format("1996935260811284484/vid/avc1/1280x720/OV5xrjtBPPNnqJuz.mp4"), "credit": L, "textimg": True},
    "women1": {"image": V.format("2045071748778065920/vid/avc1/1280x720/ubW0zSFy89rL89VG.mp4"), "credit": L, "textimg": True},
    "fair_hd": {"image": V.format("2034157186956595201/vid/avc1/1280x720/UfJCFefkGNB1kHOr.mp4"), "credit": L, "textimg": True},
    "women2": {"image": V.format("1996555582225211392/vid/avc1/1280x720/g6u3oCGDvUnCmvOk.mp4"), "credit": L, "textimg": True},
    "gig2": {"image": V.format("2045100369861300225/vid/avc1/720x1280/enLm29DduVjj_Asc.mp4"), "credit": L, "textimg": True},
}

S_BASE = "PIB backgrounder 21 Nov 2025 (29 laws into four Codes; Minimum Wages Act covered ~30% of workers; floor wage) ; Business Standard 21 Nov 2025 (codes in force from 21 Nov) ; YourStory 21 Nov 2025 (social security for 40 crore workers, appointment letters) ; Lakshmikumaran & Sridharan update (29 laws; 2002 Second National Commission on Labour; 2019-2020 passed)"
S_RULES = "KPMG flash alert 2026-127 (central rules for all four Codes notified 8 May 2026) ; Lakshmikumaran & Sridharan (central rules in force, states notify separately) ; Khaitan & Co ERGO May 2026 (FTE gratuity after one year) ; IFLR (states' rules gradual; final settlement in two working days) ; News On AIR 1 Jan 2026 (draft rules)"
S_GIG = "PIB / labour.gov.in pib2192463 (gig, platform, aggregators defined; aggregators 1-2% of turnover capped at 5% of payouts; Aadhaar-linked UAN) ; Business Standard 21 Nov 2025 ; The Statesman 21 Nov 2025"
S_WOM = "Tribune 21 Nov 2025 (women night shifts with consent and safeguards; equal pay; free health check-ups above 40) ; PIB backgrounder 4 Dec 2025 (BOCW; wage payment time limits) ; Business Today 21 Nov 2025 (women in grievance committees)"

# Specials v2 (Vijay, 3 Dec 2026 14:16: "very lengthy and boring … make it interesting"): cold-open hook, 7 story
# acts with curiosity titles and hooks between them, official films as breaks, 15-18 min.
CH = [
 ch("LABOUR", "India", "Twenty-nine laws and a delivery rider", "Act one. Twenty-nine laws and a delivery rider.",
    "29 → 4", "laws merged into four Codes", ["In force 21 Nov 2025", "Central rules May 2026", "Old wage law: ~30% covered"], S_BASE + " ; " + S_RULES, [
   ("Picture a delivery rider, racing through traffic with your dinner.", "gig"),
   ("Until recently, as far as India's labour laws were concerned, he did not exist.", ("gig", 10)),
   ("Those laws were spread across twenty-nine separate central acts, some older than Independence.", "q:old factory workers vintage india|factory,workers"),
   ("The minimum wage law covered only listed jobs, about thirty percent of workers.", "wages"),
   ("Most workers had no written contract and no social security at all.", "q:indian daily wage workers street|workers,street"),
   ("Employers, meanwhile, juggled piles of registers, returns and licences under different laws.", "q:indian businessman office documents|business,documents"),
   ("A national labour commission had recommended merging the laws back in twenty oh two.", ("atma1", 10)),
   ("Parliament finally passed four Codes, on wages, industrial relations, social security, and safety and working conditions.", "impl"),
   ("They came into force on the twenty-first of November, twenty twenty-five, and the central rules followed in May twenty twenty-six.", ("impl", 15)),
   ("States are notifying their own rules, and several already have.", "atma2"),
   ("Here is the Labour Ministry's own short video on the change.", ("impl", 0)),
 ]),
 film("India", "Official video: the Labour Codes are here", "The Labour Ministry's video on the four Labour Codes.", "impl", 0, 50,
      "This official video introduces the four Labour Codes.", "Ministry of Labour & Employment (X) ; " + S_BASE),
 ch("LABOUR", "India", "Day one: a letter and a fair wage", "Act two. Day one: a letter and a fair wage.",
    "100%", "workers with a minimum wage right", ["Written appointment letter", "Floor wage across India", "Pay on time, no illegal cuts"], S_BASE + " ; " + S_WOM, [
   ("Here is your first new right, and it is just one sheet of paper.", "atma2"),
   ("Every employer must now give every worker a written appointment letter, with the job, the pay and the benefits.", ("atma2", 10)),
   ("That paper protects you in a dispute, and helps you get a loan or rent a home.", "q:indian worker reading letter|letter,worker"),
   ("Second, every worker in every sector now has a legal right to a minimum wage.", "wages"),
   ("The Centre sets a national floor wage, and no state can go below it.", ("wages", 15)),
   ("Third, pay must come on time: daily workers at the end of the shift, monthly workers within days of the month's end.", "q:indian rupee notes salary hand|rupee,salary"),
   ("No unauthorised cuts. Overtime only with your consent, and at least double the normal rate.", "q:factory worker night shift india|factory,night"),
   ("Leave a job, and your final settlement should generally be done within two working days.", "q:indian office worker leaving desk|office,worker"),
   ("Fixed-term staff now earn gratuity after one year, not five, and get the same pay as permanent staff.", "atma1"),
   ("For millions of informal workers, it is the first time a minimum wage is a legal right everywhere.", "q:indian daily wage workers street|workers,street"),
   ("Watch the Ministry's own video on it.", ("wages", 0)),
 ]),
 film("India", "Official video: timely wages and benefits", "The Labour Ministry's video on timely minimum wages and benefits.", "wages", 0, 49,
      "This official video explains timely minimum wages and benefits.", "Ministry of Labour & Employment (X) ; " + S_BASE),
 ch("LABOUR", "India", "The delivery rider's new safety net", "Act three. The delivery rider's new safety net.",
    "1–2%", "of app turnover to a fund", ["Gig work defined in law", "Aadhaar-linked account", "Health, accident, old age"], S_GIG, [
   ("Back to our delivery rider.", "gig"),
   ("For the first time, Indian law defines gig work, platform work and the aggregators that run the apps.", "gig2"),
   ("Those companies must now put one to two percent of their annual turnover into a social security fund.", ("gig2", 15)),
   ("That is capped at five percent of what they pay their gig and platform workers.", "q:food delivery rider scooter city|delivery,rider"),
   ("The rider gets an Aadhaar-linked universal account number, so his benefits follow him from one app to another, and one state to another.", "q:app driver car phone india|driver,phone"),
   ("The fund can pay for health cover, accident insurance and old-age protection.", "q:indian hospital patient bed care|hospital,patient"),
   ("To claim it, gig workers need to register on the government's portal.", "q:young man phone registration app|phone,registration"),
   ("For lakhs of young Indians who earn through apps, that is a real safety net.", ("gig", 20)),
   ("Here is how the Ministry explains it.", ("gig2", 0)),
 ]),
 film("India", "Official video: social security for gig and platform workers", "The Labour Ministry's video on social security for gig and platform workers.", "gig2", 0, 53,
      "This official video explains social security for gig and platform workers.", "Ministry of Labour & Employment (X) ; " + S_GIG),
 ch("LABOUR", "India", "Forty crore covered: health after forty", "Act four. Forty crore covered: health after forty.",
    "40 CR", "workers in social security", ["Free check-up above 40", "Benefits move with migrants", "Building workers protected"], S_BASE + " ; " + S_WOM, [
   ("The government says the Codes bring about forty crore workers into social security.", "social"),
   ("If you are above forty, your employer must now give you a free health check-up every year.", "q:doctor checking patient india clinic|doctor,patient"),
   ("ESIC health cover is being extended to every district, including hazardous units.", ("social", 10)),
   ("Contract workers get health and social security from the main employer.", "q:indian contract workers factory|workers,factory"),
   ("Migrant workers can carry their benefits from one state to another.", "q:indian railway station passengers luggage|railway,passengers"),
   ("Think of a mason who moves from Bihar to Maharashtra for a new project.", "bocw"),
   ("He no longer loses his welfare benefits, he gets the minimum wage, safety gear at the site, and a free annual check-up.", ("bocw", 15)),
   ("Family now includes parents-in-law for benefits, which helps women workers.", "q:indian joint family portrait|family,portrait"),
   ("Mines, plantations and building sites face stricter safety rules, and work is capped at forty-eight hours a week.", "q:construction site workers helmets india|construction,helmets"),
   ("The Ministry's video on building workers says it best.", ("bocw", 0)),
 ]),
 film("India", "Official video: stronger rights for construction workers", "The Labour Ministry's video on building and construction workers.", "bocw", 0, 50,
      "This official video explains stronger rights for construction workers.", "Ministry of Labour & Employment (X) ; " + S_WOM),
 ch("LABOUR", "India", "Women: night shifts, mines and equal pay", "Act five. Women: night shifts, mines and equal pay.",
    "EQUAL", "pay for equal work", ["All sectors open", "Night shifts with consent", "Women on grievance panels"], S_WOM, [
   ("For decades, women were kept out of some jobs by law, for their own protection, it was said.", "fair"),
   ("Now women can work in every kind of establishment, including mines and heavy industry.", "women1"),
   ("They can work night shifts, but only with their consent, and with safety and transport arranged by the employer.", "q:indian women workers factory night|women,factory"),
   ("Discrimination in hiring, pay and conditions is banned, and equal pay for equal work is the law.", "equalpay"),
   ("Workplace grievance committees must include women.", "women2"),
   ("Maternity benefits continue, with clearer rules.", "q:indian working mother office|mother,office"),
   ("Economists say getting more women into paid work is one of the biggest ways to grow India's economy.", "fair_hd"),
   ("Here is the Ministry's film on equal pay.", ("equalpay", 0)),
 ]),
 film("India", "Official video: equality at work, equality in pay", "The Labour Ministry's video on equal pay for equal work.", "equalpay", 0, 64,
      "This official video explains equal pay for equal work.", "Ministry of Labour & Employment (X) ; " + S_WOM),
 ch("LABOUR", "India", "One licence, not dozens: the employer's side", "Act six. One licence, not dozens: the employer's side.",
    "1 + 1 + 1", "registration, licence, return", ["Fixed-term hiring allowed", "300-worker threshold", "Re-skilling fund"], S_BASE + " ; " + S_RULES, [
   ("Now flip the table, and sit in the owner's chair.", "q:indian small factory owner office|factory,owner"),
   ("Instead of many registers, licences and returns, there is now one registration, one licence and one return.", "q:indian businessman office documents|business,documents"),
   ("One definition of wages makes provident fund, gratuity and bonus easier to calculate.", "q:calculator accounts small business|accounts,calculator"),
   ("Fixed-term hiring is allowed across sectors, for projects and seasons.", "atma1"),
   ("Firms with up to three hundred workers can make staffing decisions without prior government permission, up from one hundred.", ("atma1", 15)),
   ("If a worker is retrenched, the employer pays fifteen days' wages into a re-skilling fund for that worker.", "q:indian workers training skill centre|training,workers"),
   ("Workplaces with twenty or more workers need a grievance committee, so small problems are solved without court.", "q:office meeting discussion india|meeting,office"),
   ("Inspectors now also act as facilitators, guiding firms on how to comply.", "atma2"),
   ("The bet is that simpler rules mean more formal hiring, and more factories choosing India.", "q:shipping containers port india|containers,port"),
   ("But a law is only as good as its use.", ("impl", 20)),
 ]),
 ch("LABOUR", "India", "Your checklist, and what is still pending", "Act seven. Your checklist, and what is still pending.",
    "✔", "know your rights", ["Ask for your letter", "Check PF and ESI deposits", "Gig workers: register"], S_BASE + " ; " + S_RULES, [
   ("Because labour is shared by the Centre and the states, full benefits depend on every state notifying its rules.", "impl"),
   ("Trade unions have raised concerns about some provisions, and the government says talks will continue with all sides.", "q:indian workers meeting union hall|meeting,workers"),
   ("Meanwhile, here is your checklist.", "atma2"),
   ("Ask for a written appointment letter with your job, pay and benefits.", "q:indian worker reading letter|letter,worker"),
   ("Check your wage is not below the minimum for your state and job.", "wages"),
   ("Check that your provident fund and health insurance money is actually deposited.", "q:indian man phone banking app|phone,banking"),
   ("Above forty? Ask about your free annual health check-up.", "q:doctor checking patient india clinic|doctor,patient"),
   ("Work through an app? Register on the government's portal for gig and platform workers.", "gig2"),
   ("Have a complaint? Use your grievance committee or the labour department helpline.", "q:customer care helpline phone call|helpline,phone"),
   ("Twenty-nine old laws, replaced by four.", "atma1"),
   ("And the delivery rider who once did not exist in law now has a place in it.", ("gig", 25)),
 ]),
]

if __name__ == "__main__":
    feature(5, "labour_codes", "Two days, one letter, a safety net: the new Labour Codes", "VNN Special",
            "Two working days. That is how fast your final dues should now be settled when you leave a job. Not months. Days. It is one of dozens of changes in India's four new Labour Codes. In this VNN Special: the delivery rider's new safety net, the free health check-up after forty, and the one letter every worker must now get on day one.",
            CH, MEDIA, youtube={'title': 'New Labour Codes Explained: Your Rights at Work, Wages & Gig Workers | VNN Special', 'hook': 'NEW LABOUR CODES', 'hook2': 'WAGES • GIG WORKERS • WOMEN', 'first': "India's four new Labour Codes explained: minimum wage for every worker, appointment letters, gratuity after one year, free health check-ups, women's night shifts, social security for gig and platform workers, and what changes for employers.", 'tags': ['Labour Codes', 'new labour codes', 'labour codes 2025', 'minimum wage India', 'gratuity one year', 'gig workers social security', 'Code on Wages', 'Industrial Relations Code', 'labour law India', 'fixed term employment'], 'hashtags': ['#LabourCodes', '#WorkersRights', '#VNNSpecial'], 'playlist': 'VNN Specials'})
