"""VNN Special 8 (Specials v2 format, Vijay 3 Dec 14:16) – India's 7.9% GDP growth explained: what GDP means for your
wallet, the factories, electronics and chips behind it, roads and bridges, UPI, India vs China, and what to watch.
Facts as of 5 Dec 2026 (Q2 FY27 GDP released 30 Nov 2026; RBI MPC 4 Dec 2026; next data: First Advance Estimates 7 Jan
2027, Q3 GDP 26 Feb 2027).
Trend signal (5 Dec 2026): YouTube search, this week – 'India economy': "India GDP Growth Beats Expectations: How India Is
Outpacing China" 717K/3 days, "India GDP Beats RBI: Economy grows 7.9%" 164K/4 d, "TRUMP'S 'DEAD ECONOMY' TAUNT BACKFIRES! India
GDP Grows 7.9%" 52K/4 d; 'India vs China': "INDIA IS 15 YEARS BEHIND CHINA | Viral Post" 1.23M/5 d, "Why India can NEVER be as
RICH as CHINA" 880K/5 d, Kannada "India vs China: The 15-Year Gap Explained" 150K/3 d; 'semiconductor india': 2-micron CNC
'Mother of Machines' videos 52K–574K. Family (5) India in the world + (4) money explained + (1) manufacturing. Not in slots 1–7
(Army, RBI, GST, Census, Labour, Navy, Railways); flagged on 4 Dec as the next candidate."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
MG_P = "MyGov India (X) • File photo"
PIB_P, PIB_V = "PIB India (X) • File photo", "PIB India (X) • File video"
ST_P = "MoSPI GoIStats (X) • File photo"
MODI_P, MODI_V = "Narendra Modi (X) • File photo", "Narendra Modi (X) • File video"
MEDIA = {
    # Chief Economic Adviser's 'State of the Indian economy' briefing, 30 Nov 2026 (PIB India, 764 s; title slide at ~38 s)
    "cea": {"image": V.format("amplify_video/2127375430206570496/vid/avc1/1920x1080/WyabLzNID1LMpIyv.mp4"), "credit": PIB_V},
    # MeitY semiconductor film, 30 Nov 2026 (160 s: chip, wafer, clean room ~80 s, 'Made in India. Shipped to the world.' ~104 s)
    "semi": {"image": V.format("amplify_video/2127278707463335936/vid/avc1/1280x720/1jzbbI9KJ_GF1NXO.mp4"), "credit": "MeitY (X) • File video"},
    # Ashwini Vaishnaw with India-made 2-micron 5-axis CNC machines, 14 Nov 2026 (88 s, vertical)
    "cnc": {"image": V.format("amplify_video/2121620736301539328/vid/avc1/1080x1920/v1IevzYtQlYEFaRz.mp4"), "credit": "Ashwini Vaishnaw (X) • File video"},
    # Nitish Setu over the Ganga, inaugurated by the PM 21 Nov 2026 (43 s aerials; PM with the Tricolour ~28 s)
    "setu": {"image": V.format("amplify_video/2124109032516440064/vid/avc1/1920x1080/75PJ2lJhDAxF7LEl.mp4"), "credit": MODI_V},
    # NHAI: NH-83 Oddanchatram–Madathukulam four-lane, 4 Dec 2026 (274 s; road users speak, English subtitles ~80–220 s)
    "nh83": {"image": V.format("amplify_video/2128706209083781120/vid/avc1/1920x1080/CsofWjEac1ufmoet.mp4"), "credit": "NHAI (X) • File video"},
    # RBI 4 Dec 2026 policy summary (vertical text cards: 'Highlights … 04' ~7 s, repo 6.00% ~30 s)
    "rbi": {"image": V.format("amplify_video/2128821537797263360/vid/avc1/1080x1920/kF5aWQ-EY1paZZXk.mp4"), "credit": "Reserve Bank of India (X) • File video"},
    # MyGov India cards (text)
    "mg_bse": {"image": X.format("HYnobszasAA5eGP"), "credit": MG_P, "textimg": True},      # BSE building, '7.9% GDP growth in Q2 FY27'
    "mg_upi": {"image": X.format("HYnobsmbYAAzaC0"), "credit": MG_P, "textimg": True},      # UPI 'Payment Successful', 25.47 bn Oct 2026
    "mg_port": {"image": X.format("HYnobtCacAAmB1G"), "credit": MG_P, "textimg": True},     # container port, exports card
    "mg_79": {"image": X.format("HYYDCvKagAAupIG"), "credit": MG_P, "textimg": True},       # '7.9% growth in Q2 FY27!'
    "mg_zoom": {"image": X.format("HYYDCvcbgAAFUAr"), "credit": MG_P, "textimg": True},     # quarter by quarter 7.7 / 8.6 / 7.8 / 7.9
    "mg_people": {"image": X.format("HYYDCv1aoAEgFGh"), "credit": MG_P, "textimg": True},   # 'Powered by Indians'
    "mg_modipost": {"image": X.format("HYYDCvgbYAANUMc"), "credit": "MyGov India (X) • Narendra Modi's post, file photo", "textimg": True},
    # PIB India / MoSPI cards and charts
    "pib_mfg": {"image": X.format("HYdLfXbagAAAABP"), "credit": PIB_P, "textimg": True},    # 9.6% manufacturing & construction (9.3 / 9.8)
    "pib_agri": {"image": X.format("HYdLfHHbUAAljUR"), "credit": PIB_P, "textimg": True},   # 2.1% agriculture
    "pib_bg": {"image": X.format("HYbfJEdbcAE99wN"), "credit": PIB_P, "textimg": True},     # 'India's Economy: Stronger Fundamentals, Faster Growth'
    "st_sectors": {"image": X.format("HYYxKOmbAAMoyCu"), "credit": ST_P, "textimg": True},  # sector growth bars
    "st_levels": {"image": X.format("HYYnzXzbgAACEg8"), "credit": ST_P, "textimg": True},   # GDP levels by quarter
    "npci": {"image": X.format("HYsoG_nbUAABwiA"), "credit": "NPCI (X) • File photo", "textimg": True},   # payment system statistics 3 Dec 2026
    # Narendra Modi (X)
    "modi_eas": {"image": X.format("HXUzIpqakAEzNvO"), "credit": MODI_P},      # East Asia Summit line-up, Nov 2026
    "modi_eas2": {"image": X.format("HXUzNXDbIAAMqbE"), "credit": MODI_P},     # 21st East Asia Summit family photo
    "modi_meet": {"image": X.format("HX0bYWEakAAhFk1"), "credit": MODI_P},     # PM greets a visiting leader in Delhi, 23 Nov 2026
}

S_GDP = ("MoSPI press note 30 Nov 2026, GDP estimates Q2 2026-27, base 2022-23 (real GDP +7.9%, Rs 81.39 lakh crore vs Rs 75.41 lakh crore; "
         "Q1 7.8%; nominal +12.5% to Rs 89.84 lakh crore; manufacturing 9.3%, construction 9.8%, utilities 10.8%, financial/real estate/"
         "professional 11.8%, trade/transport 6.9%, agriculture 2.1%, mining -5.2%; PFCE 7.1%, GFCF 10.4%, exports 15.3%, imports 1.6%; "
         "H1 7.9%; next: FAE 7 Jan 2027, Q3 26 Feb 2027) ; DD News / PIB 30 Nov 2026 (same figures; PM Modi on X: 'India remains a GLOBAL "
         "BRIGHT SPOT … emphasis on REFORMS WILL CONTINUE') ; ThePrint 30 Nov 2026 (beat RBI's 7.2% forecast; investment 35.8% of GDP; "
         "government consumption -0.9%)")
S_CEA = ("PIB India (X) 30 Nov 2026 (CEA Dr V. Anantha Nageswaran, 'State of the Indian economy' briefing: export growth and machinery "
         "exports; nominal GDP +12.5%) ; ThePrint 30 Nov 2026 (CEA: effects of structural reforms of the last 12 years feeding through; "
         "H2 may slow to about 6.4%, full year around 7%)")
S_GST = ("All India Radio News 1 Dec 2026 (gross GST Nov 2026 over Rs 2.16 lakh crore, up over 27% from Rs 1.70 lakh crore) ; "
         "Oneindia / Outlook Business 1 Dec 2026 (27.2%, domestic and import revenue)")
S_ELEC = ("All India Radio News 17 Nov 2026 (electronics exports Apr–Sep FY27 up 44% to about $32 bn; smartphones over $18 bn) ; "
          "Drishti IAS 21 Nov 2026 ($31.97 bn vs $22.20 bn; smartphones $18.17 bn, +35.8%; non-smartphone +56.5%)")
S_CNC = ("Ashwini Vaishnaw (X) 14 Nov 2026 ('Designed in India, Made in India 5-axes precision CNC machines with the accuracy of 2 "
         "microns … human hair is about 80 microns') ; MeitY (X) 20 Nov 2026 (same machines)")
S_SEMI = ("Telangana Today 23 Nov 2026 (12 semiconductor projects approved, about Rs 1.64 lakh crore: 1 fab, 2 compound fabs, 9 "
          "packaging units; ISM 2.0 in Budget 2026-27; India second-largest mobile phone maker) ; IANS 28 Jun 2026 (12 projects, Rs 1.64 "
          "lakh crore) ; MeitY (X) 30 Nov 2026 (ISM film)")
S_INFRA = ("Union Budget 2026-27 – Angel One / Outlook Business / The Statesman 1 Feb 2026 (Centre's capex Rs 12.2 lakh crore for FY27) ; "
           "MoSPI 30 Nov 2026 (construction 9.8%, GFCF 10.4%)")
S_SETU = ("Narendra Modi (X) 21 Nov 2026 (inaugurated Nitish Setu over the Ganga, eases travel between north and south Bihar) ; Free "
          "Press Journal 21 Nov 2026 (19.7 km incl. 9.7 km main bridge, about Rs 4,280 crore, Kachhi Dargah, Patna – Bidupur, Vaishali, "
          "extradosed cable-stayed) ; Open / Outlook Traveller Nov 2026 (Rs 4,280 crore, six-lane)")
S_NH83 = "NHAI (X) 30 Nov 2026 (Madurai Ring Road Phase I ~30 km, NH-744A, diverts through traffic and heavy vehicles) ; NHAI (X) 1 Dec 2026 (Jammu Ring Road NH-244A) ; NHAI (X) 4 Dec 2026 (45-km Oddanchatram–Madathukulam section of NH-83 four-laned, about Rs 1,608 crore; road users: 'We can save a lot of time')"
S_UPI = ("DD India / PTI 1 Dec 2026 (NPCI: UPI Nov 2026 24.72 bn transactions, Rs 31.13 lakh crore, 824 million a day, volume +21%, value "
         "+18%; Oct record Rs 31.53 lakh crore, 25.47 bn) ; Free Press Journal / Business Today 1 Dec 2026 (824 million a day, about 9,500 "
         "payments a second)")
S_WORLD = ("China NBS 21 Oct 2026 (China GDP Q3 2026 +4.5%, first three quarters +4.6%) ; CGTN 19 Oct 2026 (4.5%) ; IMF WEO Oct 2026 via DD "
           "India 13 Oct 2026 (India 7% FY27 and FY28, China 4.5% in 2026, US 2.3%, world 3.1%; only major economy revised up) ; Kuwait "
           "Times / Business Today 16 Oct 2026 (IMF: India fourth-largest economy in 2027, overtaking Japan) ; CEOWORLD 5 Nov 2026 (IMF 2026 "
           "nominal GDP: US 32.64, China 21.55, India 4.06 trillion dollars, India 6th; 3rd by PPP at 19.2 trillion) ; Asia News Network 2026 (India sixth in IMF list after weaker rupee)")
S_RBI = ("RBI (X) 4 Dec 2026 (repo +50 bps to 6.00%, GDP 2026-27 7.5%, CPI 5.3%) ; Upstox / Business Standard 4 Dec 2026 (Governor "
         "Sanjay Malhotra: 'Domestic economic activity remains strong'; Q3 7.5%, Q4 7.1%; FY27 CPI 5.3%)")

# Specials v2: cold-open hook, 7 acts with curiosity titles (scene/question → hook), 4 official film breaks, ~15–16 min.
CH = [
 ch("ECONOMY", "New Delhi", "Seven point nine: the number that beat every forecast", "Act one. Seven point nine: the number that beat every forecast.",
    "7.9%", "GDP growth, July to September", ["Beat RBI's 7.2% forecast", "China grew 4.5%", "Released 30 November"], S_GDP + " ; " + S_WORLD, [
   ("Thirtieth of November, four in the afternoon, New Delhi.", "pib_bg"),
   ("The statistics ministry publishes one number, and it spreads across the country within minutes.", "st_levels"),
   ("Seven point nine percent.", "mg_79"),
   ("That is how fast India's economy grew between July and September, compared with a year earlier.", "mg_bse"),
   ("The Reserve Bank had expected about seven point two.", ("rbi", 8)),
   ("India beat that forecast, and not by a little.", "mg_zoom"),
   ("Government spending actually fell slightly, so this growth came from factories, builders, exporters and shoppers.", "pib_mfg"),
   ("In the same months, China grew four and a half percent.", "q:shanghai skyline evening|shanghai,skyline"),
   ("Prime Minister Narendra Modi wrote that India remains a global bright spot.", "mg_modipost"),
   ("He added that reforms will continue with greater vigour.", "modi_eas"),
   ("Online, people are arguing about a viral post that says India is fifteen years behind China.", "q:indian young people using smartphones|smartphone,india"),
   ("Tonight, we look at what the numbers really say.", "st_sectors"),
   ("But first, a simple question: what is GDP, and why should your family care?", "mg_people"),
 ]),
 ch("ECONOMY", "Across India", "What GDP really means for your wallet", "Act two. What GDP really means for your wallet.",
    "₹81 L CR", "India's output in one quarter", ["Up from ₹75 lakh crore", "Nominal growth: 12.5%", "GST: ₹2.16 lakh crore"], S_GDP + " ; " + S_GST, [
   ("Picture every chapati sold, every car made, every haircut and every train ticket in India, added together.", "q:indian street market busy shoppers|market,shoppers"),
   ("That total is GDP, gross domestic product.", "st_levels"),
   ("Between July and September, India produced goods and services worth about eighty-one lakh crore rupees, at constant prices.", ("st_levels", None)),
   ("A year earlier, it was about seventy-five lakh crore.", "mg_zoom"),
   ("Counted in today's prices, the economy grew twelve and a half percent.", "pib_bg"),
   ("Why does that matter to you?", "q:indian family shopping supermarket|family,shopping"),
   ("Divide GDP by the number of people, and you get the average income, which rises when the economy grows faster than the population.", "q:indian family at home living room|family,home"),
   ("When the economy grows, companies hire, shops sell more, and salaries have room to rise.", "q:indian office workers team meeting|office,workers"),
   ("Governments also collect more tax, without raising rates.", "q:indian shopkeeper billing counter|shop,counter"),
   ("In November, GST collections crossed two lakh sixteen thousand crore rupees, up about twenty-seven percent in a year.", "q:indian shopkeeper billing counter customer|shop,billing"),
   ("That money pays for roads, schools, hospitals and free ration.", "q:indian school children classroom|school,children"),
   ("To explain the numbers, the government's Chief Economic Adviser stood in front of a screen full of charts.", "cea"),
   ("Here is what he showed.", ("cea", 38)),
 ]),
 film("New Delhi", "Official film: the Chief Economic Adviser explains", "The Chief Economic Adviser, Doctor V. Anantha Nageswaran, on the state of the Indian economy.", "cea", 36, 90,
      "This official video shows the Chief Economic Adviser explaining India's growth numbers.", S_CEA),
 ch("ECONOMY", "Bengaluru, Karnataka", "Made in India, shipped to the world", "Act three. Made in India, shipped to the world.",
    "$32 BN", "electronics exports, six months", ["Electronics exports up 44%", "Manufacturing up 9.3%", "12 chip projects approved"], S_GDP + " ; " + S_ELEC + " ; " + S_CNC + " ; " + S_SEMI, [
   ("A human hair is about eighty microns thick.", "q:macro close up human hair strand|hair,macro"),
   ("Now picture a machine that cuts metal to an accuracy of two microns.", "cnc"),
   ("In November, Electronics Minister Ashwini Vaishnaw showed off exactly that: five-axis precision machines, designed and made in India.", ("cnc", 18)),
   ("His message was simple: Indian factories are no longer just assembling parts.", ("cnc", 45)),
   ("Manufacturing grew more than nine percent between July and September.", "pib_mfg"),
   ("Look at electronics.", "q:indian factory workers assembling electronics|factory,electronics"),
   ("Between April and September, India exported electronic goods worth about thirty-two billion dollars, forty-four percent more than a year earlier.", "q:smartphone assembly line factory india|smartphone,factory"),
   ("Other electronics, like parts and circuit boards, grew even faster, by more than half.", "q:circuit board electronics manufacturing|circuit,board"),
   ("Smartphones alone brought in more than eighteen billion dollars.", "q:smartphones production line|smartphone,production"),
   ("India is now the world's second-largest maker of mobile phones.", "q:indian man using smartphone|smartphone,india"),
   ("Overall, exports grew fifteen percent in the quarter, while imports grew less than two.", "mg_port"),
   ("And the next step is chips.", ("semi", 8)),
   ("Twelve semiconductor projects have been approved, with about one lakh sixty-four thousand crore rupees of investment.", ("semi", 80)),
   ("Here is how the government tells that story.", ("semi", 104)),
 ]),
 film("India", "Official film: India's semiconductor journey", "India's semiconductor journey, in this film from the Ministry of Electronics and IT.", "semi", 0, 90,
      "This official film from the Ministry of Electronics and IT shows India's semiconductor plans.", S_SEMI),
 ch("ECONOMY", "Patna, Bihar", "Concrete, steel and a bridge over the Ganga", "Act four. Concrete, steel and a bridge over the Ganga.",
    "₹12.2 L CR", "Centre's capital spending, FY27", ["Construction up 9.8%", "Investment up 10.4%", "Nitish Setu: 19.7 km"], S_INFRA + " ; " + S_SETU + " ; " + S_GDP, [
   ("Stand on the banks of the Ganga near Patna, and look across.", ("setu", 2)),
   ("A six-lane bridge now runs all the way to Vaishali.", ("setu", 15)),
   ("It is called Nitish Setu, and with its approach roads it is nineteen point seven kilometres long.", ("setu", 34)),
   ("Prime Minister Narendra Modi opened it on the twenty-first of November.", ("setu", 28)),
   ("It is a cable-stayed design, with steel cables fanning out from short towers.", ("setu", 21)),
   ("It cost about four thousand two hundred and eighty crore rupees, and it links north and south Bihar.", ("setu", 40)),
   ("Bridges, highways and buildings like this are why construction grew nearly ten percent last quarter.", "pib_mfg"),
   ("This year's Union Budget set aside about twelve lakh twenty thousand crore rupees for the Centre's capital spending.", "q:highway construction site india|construction,highway"),
   ("That is money spent on things that last, and every crore creates work for engineers, truck drivers and cement plants.", "q:construction workers india building site|construction,workers"),
   ("Companies are investing too.", "q:indian factory construction cranes|factory,cranes"),
   ("Investment in new machines, factories and buildings grew more than ten percent.", "st_sectors"),
   ("It now makes up almost thirty-six percent of the whole economy.", "pib_bg"),
   ("Watch the bridge from the air.", ("setu", 8)),
 ]),
 film("Patna, Bihar", "Official film: Nitish Setu over the Ganga", "The new Nitish Setu over the Ganga in Bihar, in this video shared by the Prime Minister.", "setu", 0, 43,
      "This official video shows the new Nitish Setu bridge over the Ganga in Bihar.", S_SETU),
 ch("ECONOMY", "Dindigul, Tamil Nadu", "The road that gave back time", "Act five. The road that gave back time.",
    "45 KM", "NH-83 widened to four lanes", ["Oddanchatram–Madathukulam", "About ₹1,608 crore", "Opened this week"], S_NH83 + " ; " + S_INFRA, [
   ("Big numbers can feel far away, so let us go to one road in Tamil Nadu.", ("nh83", 14)),
   ("The stretch of National Highway eighty-three between Oddanchatram and Madathukulam used to be a narrow, busy road.", ("nh83", 30)),
   ("Now forty-five kilometres of it are four lanes wide.", ("nh83", 137)),
   ("The upgrade cost about one thousand six hundred and eight crore rupees.", ("nh83", 22)),
   ("The new road has wide lanes, a divider in the middle, and emergency SOS phones along the way.", ("nh83", 55)),
   ("Roads like this are being built across the country.", ("nh83", 255)),
   ("Madurai is getting a thirty-kilometre ring road to keep heavy trucks out of the city.", "q:madurai city aerial view|madurai,city"),
   ("For farmers taking vegetables to market, for buses and for trucks, that means fewer hours on the road.", ("nh83", 160)),
   ("Listen to the people who use it every day.", ("nh83", 96)),
 ]),
 film("Dindigul, Tamil Nadu", "Official film: the people of NH-83", "People who use the new four-lane NH-83 in Tamil Nadu, in this film from the National Highways Authority of India.", "nh83", 75, 75,
      "This official film shows road users on the new four-lane NH-83 in Tamil Nadu.", S_NH83),
 ch("ECONOMY", "Across India", "Twenty-four billion taps", "Act six. Twenty-four billion taps.",
    "824 MN", "UPI payments a day, November", ["24.72 billion payments", "₹31 lakh crore moved", "Up 21% in a year"], S_UPI + " ; " + S_GDP, [
   ("Buy tea at a stall, and you probably did not pay in cash.", "q:indian tea stall qr code payment|tea,payment"),
   ("You scanned a code and tapped your phone.", "mg_upi"),
   ("In November, Indians did that twenty-four point seven billion times on UPI.", "npci"),
   ("That is about eight hundred and twenty-four million payments every day, or roughly nine thousand five hundred every second.", "q:qr code payment shop india smartphone|qr,payment"),
   ("Together, they moved more than thirty-one lakh crore rupees.", ("npci", None)),
   ("In October, UPI set a record, moving more than thirty-one and a half lakh crore rupees in one month.", "mg_upi"),
   ("Even a tea seller does not need a card machine, only a printed QR code.", "q:qr code sticker shop india|qr,shop"),
   ("The number of payments rose twenty-one percent in a single year.", "q:indian vegetable vendor customer phone|vendor,phone"),
   ("This is part of why services are booming.", "q:indian bank branch customers|bank,customers"),
   ("Finance, real estate, IT and professional services grew nearly twelve percent last quarter.", "st_sectors"),
   ("A small shop owner with a QR code now has a record of sales, and that record can help them get a loan.", "q:small shop owner india smiling|shop,owner"),
   ("So India is growing fast at home. But how does it really compare with China?", "q:indian flag waving sky|flag,india"),
 ]),
 ch("ECONOMY", "India and the world", "India versus China: what the numbers really say", "Act seven. India versus China: what the numbers really say.",
    "7%", "IMF forecast for India, FY27", ["Fastest major economy", "China: 4.5% in 2026", "No. 4 by 2027"], S_WORLD + " ; " + S_GDP, [
   ("Here is the honest picture.", "modi_eas2"),
   ("China's economy is still more than five times bigger than India's in dollars.", "q:china container port cranes|port,cranes"),
   ("That gap was built over decades, and no single quarter closes it.", "q:shanghai skyline evening|shanghai,skyline"),
   ("But the speed has changed.", "mg_79"),
   ("Measured in dollars, India is the world's sixth-largest economy today.", "q:new delhi india gate aerial|delhi,india gate"),
   ("Measured by what money actually buys at home, called purchasing power, India is already third.", "q:indian middle class family shopping mall|mall,family"),
   ("The International Monetary Fund expects India to grow about seven percent this year, the fastest of any major economy.", "mg_bse"),
   ("It expects China to grow about four and a half percent, and the world about three.", "q:world map globe economy|globe,map"),
   ("The IMF also says India should overtake Japan in twenty twenty-seven, to become the world's fourth-largest economy.", "q:mumbai skyline bandra worli sea link|mumbai,skyline"),
   ("At the East Asia Summit in November, Prime Minister Narendra Modi told world leaders that the world needs peace, prosperity and predictability.", "modi_eas"),
   ("Visiting leaders are coming to Delhi to talk about trade and connectivity.", "modi_meet"),
   ("And India's biggest advantage is its people: a young workforce, and hundreds of millions of new consumers.", "q:indian young graduates celebrating|graduates,india"),
   ("So is the journey over? Not yet.", "q:mumbai street crowd evening|mumbai,crowd"),
 ]),
 ch("ECONOMY", "India", "What it means for you, and what to watch", "Act eight. What it means for you, and what to watch.",
    "6.00%", "RBI repo rate after 4 December", ["Farm growth only 2.1%", "Repo rate raised to 6%", "Next GDP data: 7 January"], S_GDP + " ; " + S_RBI + " ; " + S_CEA, [
   ("Not every part of the economy is racing.", "pib_agri"),
   ("Farm output grew just two percent, after bad weather hurt the foodgrain crop.", "q:indian farmer field crop|farmer,field"),
   ("Prices are rising too.", "q:indian vegetable market prices|vegetables,market"),
   ("On the fourth of December, the Reserve Bank raised its repo rate to six percent, so some home and car loan EMIs may go up.", ("rbi", 30)),
   ("At the same time, it raised its growth forecast for the year to seven and a half percent.", ("rbi", 53)),
   ("The Chief Economic Adviser expects growth to slow a little in the second half, but still to land around seven percent for the full year.", ("cea", 200)),
   ("So what does seven point nine mean for you?", "mg_people"),
   ("More factories and exports mean more jobs for young people.", "q:indian factory young workers|factory,workers"),
   ("New roads and bridges mean shorter journeys and cheaper transport.", ("nh83", 137)),
   ("Fast, cheap digital payments mean a small shop can grow like a big one.", "mg_upi"),
   ("Watch two dates: the seventh of January, when the first full-year estimate comes out, and the twenty-sixth of February, for the next quarter.", "st_levels"),
   ("The viral post said India is fifteen years behind China.", "q:indian young people using smartphones|smartphone,india"),
   ("The numbers say something simpler: India is the fastest-growing major economy in the world, and the race has just begun.", "mg_79"),
 ]),
]

if __name__ == "__main__":
    d = feature(8, "gdp_growth", "Seven point nine: how India's economy is outpacing the world", "VNN Special",
            "Seven point nine percent. That is how fast India's economy grew this summer, faster than every forecast, and faster than China. In this VNN Special: what GDP really means for your wallet, the factories and bridges behind the number, and the honest answer to one question everyone is asking: is India catching up with China?",
            CH, MEDIA, youtube={
                'title': "India GDP 7.9% Explained: How India Is Outpacing China | VNN Special",
                'hook': '7.9% vs CHINA 4.5%', 'hook2': 'WHAT IT MEANS FOR YOU',
                'first': "India's GDP grew 7.9% in Q2 FY27 (July–September 2026), beating the RBI's forecast while China grew 4.5%. What GDP means for your wallet, the factories, electronics exports, chips, roads and UPI behind the number, and India vs China explained.",
                'tags': ['India GDP', 'India GDP growth', 'GDP 7.9%', 'Q2 FY27 GDP', 'India GDP July September 2026', 'India vs China economy', 'India vs China GDP', 'Indian economy explained', 'fastest growing major economy', 'India fourth largest economy', 'electronics exports India', 'UPI transactions November 2026', 'Nitish Setu', 'RBI repo rate 6%', 'PM Modi economy'],
                'hashtags': ['#IndiaGDP', '#IndianEconomy', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                'trend_signal': "YouTube search this week: 'India economy' – 'India GDP Growth Beats Expectations: How India Is Outpacing China' 717K/3 d, 'India GDP Beats RBI: Economy grows 7.9%' 164K/4 d; 'India vs China' – 'INDIA IS 15 YEARS BEHIND CHINA | Viral Post' 1.23M/5 d, 'Why India can NEVER be as RICH as CHINA' 880K/5 d; 2-micron CNC 'Mother of Machines' videos"})
    d["feature"].update(made="5 Dec 2026", facts_as_of="5 Dec 2026 (GDP Q2 FY27 of 30 Nov 2026; RBI MPC 4 Dec 2026; next GDP data 7 Jan 2027)")
    json.dump(d, open(__file__.replace("src_8_gdp_growth.py", "8_gdp_growth.json"), "w"), ensure_ascii=False, indent=1)
