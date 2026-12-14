"""VNN Special 14 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).
NOTE 14 Dec 2026: 14_india_canada.json is AHEAD of this file (owner-video swap per rule 4z, CEPA-concluded refresh of the intro, act one and act seven).
Do NOT re-run this file – it would bring back agency clips and pre-visit facts. Edit the JSON directly.


Theme: India and Canada – from rupture to reset, on the eve of PM Narendra Modi's visit to Toronto (11 Dec 2026) and Ottawa
(12 Dec 2026), the first bilateral visit to Canada by an Indian Prime Minister since 2015. The arc: the visit (MEA special
briefing 8 Dec) -> the 2015 visit and the 42-year gap -> the 2023-24 rupture (the then Canadian PM's allegations, India's
rejection, visas, 41 diplomats, high commissioners withdrawn/expelled) -> the turn (Carney elected, G7 Kananaskis June 2025,
high commissioners back, roadmap Oct 2025, CEPA talks launched at the G20 Nov 2025, Ottawa's Feb 2026 statement) -> Carney in
India (27 Feb-2 Mar 2026: CEPA terms of reference, C$2.6 bn Cameco uranium deal, defence dialogue, 13 university partnerships)
-> the people and the numbers (1.8 million Indo-Canadians + 1 million NRIs, 3,92,810 Indian students, trade) -> objections
and what next (Sikhs for Justice protests, Canadian critics; Carney skips the Toronto rally; Ottawa talks; CEPA "very
significant progress" per the Foreign Secretary). Facts as of 10 Dec 2026, before the visit – refresh after the Ottawa talks.

Trend signal (10 Dec 2026, YouTube search, this week, sorted by views): ANI 'It's appropriate to share stage with PM Modi?
Watch! Canadian Prime Minister Mark Carney's reply' 381K/1 d (+105K re-upload); StudyIQ 'Why is India demanding $100 billion
from Canada?' 229K/22 h; Aaj Tak 'PM Modi Canada Visit' live 171K/2 d; CPAC 'Carney faces questions on Indian PM Modi's Toronto
rally' 148K/2 d; Palki Sharma 'How India and Canada Rebuilt Their Relationship' 136K/2 d; Ankit Sir Clips 104K/1 d; Qamar
Cheema 61K/5 d (~1.2M in a day or two and rising into the visit). Bigger but not chosen: Delimitation (Special 10), Gukesh-
Sindarov World Championship (title still open, games 13/14 on 10/11 Dec), Saudi crude discount 1.0M + 512K (no official Indian
voice yet), Murugan temple row (communal angle), Arunachal-China land report (sensitive).

Official voices (films, checked frame by frame on contact sheets every 4 s and listened to with speech-to-text):
 - MEA Secretary (East) Rudrendra Tandon, special briefing 8 Dec 2026 (DD News X video, English; 17-107 s = the programme).
 - MEA Secretary (East) P Kumaran, 2 Mar 2026 (ANI X video, English; 0-64 s = the Mumbai leg of Carney's visit).
 - PM Narendra Modi, joint press statement with PM Carney, Hyderabad House, 2 Mar 2026 (ANI X video, official feed; Hindi).
 - PM Mark Carney, his own X video, 3 Mar 2026 (English, 37 s).
No stock shots: official photos/videos and VNN graphics only."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
NM = "Narendra Modi (X) • File photo"
MEA = "MEA India (X) • File photo"
MC = "Mark Carney (X) • File photo"
CPM = "Prime Minister of Canada (X) • File photo"
MEDIA = {
    # --- films / official video ---
    # DD News (X) 8 Dec 2026 MEA special briefing (107 s): Secretary (East) Rudrendra Tandon at the MEA podium, DD's Hindi
    # chyrons; English speech: Toronto 11th (hackathon award ceremony with PM Carney, reception by the Indian community),
    # Ottawa (talks with PM Carney, Governor General, dinner). 0-17 s is the end of the previous sentence.
    "tandon": {"image": V.format("amplify_video/2130268112859918336/vid/avc1/1280x720/geI15KE3a2cM258x.mp4"), "credit": "DD News (X) • MEA briefing video"},
    # ANI (X) 2 Mar 2026: MEA Secretary (East) P Kumaran briefing (134 s, English): first visit in eight years, Mumbai leg,
    # pension funds, CEPA to double trade by 2030. Same framing all through (podium, Indian flags).
    "kumaran": {"image": V.format("amplify_video/2028422334957412352/vid/avc1/1920x1080/_d0Rsf7LiOhBQWn9.mp4"), "credit": "ANI (X) • MEA briefing video"},
    # ANI (X) 2 Mar 2026: PM Narendra Modi's press statement at Hyderabad House (77 s, Hindi; official feed): welcomes PM
    # Carney, recalls the G7 welcome in Canada, 'new energy, mutual trust and positivity'. 8-12 s cut to PM Carney listening.
    "modi_mar": {"image": V.format("amplify_video/2028371383227764736/vid/avc1/1024x576/vzIDuY5ihn5H9itZ.mp4"), "credit": "ANI (X) • official feed • Narendra Modi"},
    # ANI (X) 16 Jun 2026 (video: DD): PM Modi and PM Carney at their bilateral in Evian, G7 2026 (76 s; both standing,
    # Canadian flag, Modi speaking). 0-4 s wide two-shot, 4-16 s Modi close, 16-76 s two-shot.
    "modi_evian": {"image": V.format("amplify_video/2066912698777194496/vid/avc1/1920x1080/-acLKsZkEw5oIuF0.mp4"), "credit": "ANI (X) • DD video • Narendra Modi"},
    # ANI (X) 17 Jun 2025 (source: DD): PM Modi welcomed on landing in Calgary for the G7 Summit in Kananaskis (31 s)
    "calgary": {"image": V.format("amplify_video/1934787055495561216/vid/avc1/1024x576/C7WWyi9acT4R-Ipn.mp4"), "credit": "ANI (X) • DD video • Narendra Modi"},
    # Mark Carney (X) 3 Mar 2026 (37 s, vertical, English): 'This is not merely the renewal of a relationship …' over
    # photos of his India visit (Mumbai, Hyderabad House, signing, walk with PM Modi).
    "carney": {"image": V.format("amplify_video/2028724869647794176/vid/avc1/1080x1920/7AlmzmAYGYka_Ztk.mp4"), "credit": "Mark Carney (X) • File video"},
    # --- photos ---
    # Narendra Modi (X) 2 Mar 2026: Hyderabad House – walk in, talks, press statements
    "hh_walk": {"image": X.format("HCaEu2sbEAAXFz0"), "credit": NM},
    "hh_talks": {"image": X.format("HCaEvoKbUAAuaQ3"), "credit": NM},
    "hh_lawn": {"image": X.format("HCaEwBcakAA-12x"), "credit": NM},
    "hh_press": {"image": X.format("HCaExGBa4AAp05q"), "credit": NM},
    # MEA India (X) 2 Mar 2026: arrival, Rashtrapati Bhavan forecourt, talks, exchange of agreements
    "mea_door": {"image": X.format("HCZQde2asAAT5Wc"), "credit": MEA + " • Narendra Modi"},
    "mea_rb": {"image": X.format("HCZQdevaUAAvc-8"), "credit": MEA + " • Narendra Modi"},
    "mea_talks": {"image": X.format("HCZQdexa0AADRkZ"), "credit": MEA + " • Narendra Modi"},
    "mea_mou": {"image": X.format("HCZQdetbkAAPkXT"), "credit": MEA + " • Narendra Modi"},
    # Mark Carney (X) 2 Mar 2026: exchange of agreements at Hyderabad House (Anand–Jaishankar, Goyal, Cameco/DAE)
    "mou_anand": {"image": X.format("HCaKG-rWUAAl7rm"), "credit": MC},
    "mou_goyal": {"image": X.format("HCaKG-rWoAALCot"), "credit": MC},
    "mou_shake": {"image": X.format("HCaKG-oWkAEzRG4"), "credit": MC},
    "mou_four": {"image": X.format("HCaKG_HaUAAcwpG"), "credit": MC},
    "carney_walk": {"image": X.format("HCZ1m9HaAAA5ctM"), "credit": MC + " • Narendra Modi"},
    "cpm_walk": {"image": X.format("HCafszOWwAAxpRO"), "credit": CPM + " • Narendra Modi"},
    # Narendra Modi (X) / Prime Minister of Canada (X) 16 Jun 2026: Evian G7, fourth meeting
    "evian1": {"image": X.format("HK80MQ0aEAALuIA"), "credit": NM},
    "evian2": {"image": X.format("HK80NRpaMAINMwQ"), "credit": NM},
    "evian_cpm": {"image": X.format("HK9yqHzWwAAbCDI"), "credit": CPM + " • Narendra Modi"},
    # Narendra Modi (X) 22 Nov 2025: Johannesburg G20 – Australia-Canada-India (ACITI) meeting with Albanese and Carney
    "g20_three": {"image": X.format("G6W_sdMa8AAYSVp"), "credit": NM},
    "g20_talk": {"image": X.format("G6W_tXyaAAAJsS0"), "credit": NM},
    # Anita Anand (X) 14 Oct 2026: Canada's Foreign Minister meets PM Modi in New Delhi
    "anand": {"image": X.format("HUmGjPnW8AAtwiw"), "credit": "Anita Anand (X) • File photo • Narendra Modi"},
    # MyGovIndia (X) 2 Mar 2026: PM's remark card on the uranium deal (talks photo underneath)
    "mygov_u": {"image": X.format("HCZgZeRaMAAtv7e"), "credit": "MyGovIndia (X) • File photo • Narendra Modi", "textimg": True},
}

def FX(**k): return {"fx": k}

S_VISIT = ("MEA special briefing 8 Dec 2026 (Foreign Secretary Vikram Misri: four-nation visit 10-17 Dec, 'With Canada, we have seen a "
           "reset in our ties'; Secretary (East) Rudrendra Tandon: Toronto 11 Dec – hackathon award ceremony, Indian community reception; "
           "Ottawa 12 Dec – talks with PM Carney, Governor General, dinner; 'in some sense a culmination'; 12-15 ministerial and ~12 senior "
           "official meetings since March; NSAs met three times) via DD News (X) video, IANS/Punjab Kesari 8 Dec, Daily Pioneer 8 Dec ; "
           "pm.gc.ca 4 Dec 2026 (first bilateral visit by an Indian PM since 2015; goal: CEPA, two-way trade to C$70 bn by 2030) ; "
           "PIB 10 Dec 2026 (PM's departure statement) ; Al Jazeera / Archyde 9-10 Dec 2026 (Carney will not attend the Toronto rally: 'We "
           "have a full day of events here in Ottawa on Saturday, including a bilateral meeting')")
S_2015 = ("canada.ca 15-16 Apr 2015 (joint statement: historic bilateral visit, first by an Indian PM in 42 years, Ottawa, Toronto, "
          "Vancouver 14-16 Apr 2015; first since 1973; Cameco: over 7 million pounds of uranium over five years, about C$350 million) ; "
          "CBC / Business Standard Apr 2015 (7.1 million pounds; Indira Gandhi hosted in 1973) ; VIF (Canada supplied the CIRUS reactor "
          "1954) ; MEA India-Canada bilateral brief Jan 2026 (1.8 million Indo-Canadians + 1 million NRIs; 3,92,810 Indian students as "
          "of 31 Dec 2024; CAD 13.32 bn goods trade 2024) ; Global Affairs Canada (392,810 study permit holders 2024; 1.8 million "
          "Canadians of Indian origin, 2021 census)")
S_RUPT = ("MEA bilateral brief Jan 2026 (18 Sep 2023 statement in the House of Commons, rejected by India 19 Sep; advisory 20 Sep; "
          "visa services suspended 21 Sep; resumed in part 26 Oct and e-visas 22 Nov 2023; 14 Oct 2024 India withdrew six diplomats, "
          "Canada expelled six) ; CNBC / CBC / ThePrint Oct 2023 (Canada pulled 41 of its 62 diplomats in India after India sought "
          "parity; India called the allegations 'absurd and motivated') ; Al Jazeera 9 Dec 2026 (2023 allegations; India denied them; "
          "2024 expulsions)")
S_TURN = ("MEA bilateral brief Jan 2026 (Carney congratulated 29 Apr 2025; call 6 Jun; G7 Kananaskis 16-17 Jun 2025, early return of "
          "High Commissioners, restart trade talks; Anand visit 12-14 Oct 2025, joint statement; G20 Johannesburg 23 Nov 2025: launch "
          "CEPA negotiations, USD 50 bn by 2030) ; Narendra Modi (X) 6 Jun 2025 ; Mark Carney (X) 17 Jun 2025 and 23 Nov 2025 ('could "
          "more than double our trade to $70 billion') ; HCI Ottawa (X) 23 Nov 2025 ; The Wire / Business Today / Tribune 25-26 Feb 2026 "
          "(Canadian officials: India no longer linked to violent crimes in Canada) ; CTV News 2026 (RCMP Commissioner Mike Duheme: no "
          "current clandestine activities linked to the Government of India)")
S_DELHI = ("pm.gc.ca 2 Mar 2026 joint statement + factsheet (visit 27 Feb-2 Mar, first since 2018; CEPA terms of reference, conclude "
           "by end-2026; Cameco-DAE uranium supply C$2.6 bn) ; pm.gc.ca 4 Dec 2026 (about 22 million pounds of uranium 2027-2035; 13 "
           "new university partnerships; over $5.5 bn in commercial agreements) ; MyGovIndia (X) 2 Mar 2026 (PM: 'landmark deal for a "
           "long-term uranium supply'; India-Canada Defence Dialogue; terrorism, extremism and radicalisation shared challenges) ; "
           "The Diplomat 5 Mar 2026 (eight agreements; US$1.9 bn / C$2.6 bn) ; ANI (X) 2 Mar 2026 (P Kumaran briefing)")
S_NUM = ("Global Affairs Canada (2025 two-way goods and services trade C$30.4 bn incl. C$11.0 bn goods) ; Deccan Herald 2026 citing the "
         "Commerce Ministry, 29 Nov 2026 (India-Canada goods trade 2025-26 US$7,955.92 mn, -8.23%; exports US$4,671.11 mn, +10.63%; "
         "imports US$3,284.82 mn, -26.14%; surplus US$1,386.29 mn; Canada's services exports to India C$15.1 bn in 2025) ; MEA brief "
         "Jan 2026 (Canadian portfolio investment in India over CAD 100 bn; 3,92,810 students) ; Asia Pacific Foundation of Canada "
         "(Indians 41% of new study permits 2022) ; Business Standard Apr 2026 (Indian share of new permits below 10% in 2025)")
S_NEXT = ("Al Jazeera 9 Dec 2026 (Sikhs for Justice protest in Toronto; critics in Canada on rights and foreign interference) ; "
          "Tribune Feb 2026 (Sikh activists criticise the reset) ; The Hindu 8 Dec 2026 (Misri to the parliamentary committee 7 Dec: "
          "India-Canada FTA talks 'very significant' progress; too early to say about an announcement) ; MyGovIndia (X) 2 Mar 2026 "
          "(terrorism, extremism, radicalisation) ; IANS 8 Dec 2026 (NSAs met three times) ; ANI (X) 7 Dec 2026 (G20 Miami 14-15 Dec)")

CH = [
 ch("WORLD", "New Delhi to Toronto", "Eleven years later", "Act one. Eleven years later.",
    "11 YEARS", "since the last bilateral visit", ["Toronto 11 December", "Ottawa 12 December", "Reset after rupture"], S_VISIT, [
   ("This morning, Prime Minister Narendra Modi left Delhi on a four-nation tour, and on its second stop he will land in Canada.", "evian1"),
   ("Toronto on the eleventh of December, Ottawa on the twelfth.", FX(type="timeline", title="The Prime Minister's week", items=[["10 Dec", "Prague"], ["11 Dec", "Toronto"], ["12 Dec", "Ottawa"], ["14-15 Dec", "G20, Miami"], ["Then", "Belgium"]], active=2)),
   ("It is the first bilateral visit to Canada by an Indian Prime Minister in eleven years.", FX(type="number", value=11, suffix=" YEARS", label="since the last bilateral visit", sub="April 2015 to December 2026", kicker="The gap")),
   ("Just two years ago, that would have sounded impossible.", FX(type="title", kicker="October 2024", text="Top diplomats sent home")),
   ("In October twenty twenty-four, the two countries had pulled out or expelled each other's top diplomats, and visas had once been frozen.", FX(type="versus", title="High commissioners in each other's capital", left=["0", "OCT 2024"], right=["2", "SEPT 2025"], note="both posts filled again from September 2025")),
   ("Today, India's Foreign Secretary Vikram Misri describes it in one word.", FX(type="quote", text="With Canada, we have seen a reset in our ties.", name="Vikram Misri", role="Foreign Secretary • MEA special briefing, 8 December 2026")),
   ("Since Canada's Prime Minister came to Delhi in March, ministers have met twelve to fifteen times, and the two National Security Advisers three times.", FX(type="number", value=15, suffix=" MEETINGS", label="ministerial meetings since March 2026", sub="12 to 15 • plus about 12 senior-official meetings • NSAs met three times", kicker="Busy diplomacy")),
   ("In Ottawa, the two leaders will try to close a trade deal meant to more than double trade by the end of the decade.", FX(type="title", kicker="On the table", text="Trade • Energy • Security • Tech")),
   ("Canada's Prime Minister Mark Carney says he looks forward to welcoming Prime Minister Modi.", "evian_cpm"),
   ("But Mr Carney has also said he will not be at the Prime Minister's community event in Toronto, because of a full day of talks in Ottawa.", "modi_evian"),
   ("And outside, some groups have promised protests.", FX(type="title", kicker="Outside the venues", text="Protests promised")),
   ("So how did two democracies with millions of shared families fall so far apart, and then climb back so fast?", ("modi_evian", 16)),
   ("First, here is the official plan for the visit, from the Ministry of External Affairs.", ("tandon", 20)),
 ]),
 film("New Delhi", "The plan for Canada", "The Ministry of External Affairs on the Prime Minister's Canada programme.", "tandon", 17, 89,
      "This official video shows the Ministry of External Affairs explaining the Prime Minister's programme in Toronto and Ottawa.",
      S_VISIT, tag="IN THEIR OWN WORDS",
      speaker={"name": "Rudrendra Tandon", "role": "Secretary (East), MEA • Special briefing, 8 December 2026"}),
 ch("WORLD", "Ottawa", "Forty-two years of waiting", "Act two. Forty-two years of waiting.",
    "42 YEARS", "gap before the 2015 visit", ["1973 to 2015", "Uranium returns", "1.8 million Indo-Canadians"], S_2015, [
   ("April twenty fifteen, Ottawa, and an Indian Prime Minister walks into Canada's Parliament for talks for the first time in a generation.", FX(type="title", kicker="15 April 2015", text="Modi in Ottawa")),
   ("Before Prime Minister Modi, the last Indian Prime Minister on a bilateral visit to Canada was Indira Gandhi, in nineteen seventy-three.", "calgary"),
   ("That is a gap of forty-two years.", FX(type="number", value=42, suffix=" YEARS", label="without a bilateral visit", sub="1973 to 2015", kicker="The long silence")),
   ("The chill had a history: Canada had helped build India's first research reactor, CIRUS, in the nineteen fifties, and cut nuclear cooperation after India's nineteen seventy-four test.", FX(type="timeline", title="Canada, India and the atom", items=[["1950s", "CIRUS reactor"], ["1974", "India's first test"], ["1974", "Cooperation frozen"], ["2015", "Uranium deal"]], active=3)),
   ("In twenty fifteen, that wall came down with a contract for Canadian uranium to fuel Indian power plants.", FX(type="number", value=7.1, dec=1, suffix=" MN LB", label="of Canadian uranium, 2015 to 2020", sub="Cameco and India's Department of Atomic Energy • about C$350 million", kicker="2015")),
   ("The visit also went to Toronto and Vancouver, where the Indian community filled a stadium to hear him.", FX(type="title", kicker="Toronto, April 2015", text="A packed coliseum")),
   ("That community is the real bridge between the two countries.", FX(type="title", kicker="The living bridge", text="Nearly 3 million people")),
   ("More than one point eight million Canadians are of Indian origin, and about one million more are Indian citizens living there.", FX(type="number", value=2.8, dec=1, suffix=" MILLION", label="Indo-Canadians and Indians in Canada", sub="1.8 million of Indian origin + about 1 million Indian citizens • MEA", kicker="The diaspora")),
   ("That is roughly one in every fifteen people in Canada.", FX(type="ring", value=7, suffix="%", label="of Canada's people", sub="about 2.8 million of some 42 million", kicker="One in fifteen")),
   ("At the end of twenty twenty-four, three lakh ninety-two thousand eight hundred and ten Indian students were studying there, the largest group from any country.", FX(type="number", value=392810, label="Indian students in Canada", sub="as of 31 December 2024 • the largest group", kicker="Students")),
   ("In twenty twenty-four, the two countries traded goods worth more than thirteen billion Canadian dollars.", FX(type="number", value=13.3, dec=1, prefix="C$", suffix=" BN", label="goods trade in 2024", sub="Indian exports C$8.0 bn • imports C$5.3 bn", kicker="Trade")),
   ("Families, students and business were all growing together.", "g20_three"),
   ("And then, on one afternoon in September twenty twenty-three, everything stopped.", FX(type="title", kicker="18 September 2023", text="Everything stopped")),
 ]),
 ch("WORLD", "Ottawa and New Delhi", "The rupture", "Act three. The rupture.",
    "41", "Canadian diplomats withdrawn", ["Visas suspended", "Allegations rejected", "Envoys withdrawn"], S_RUPT, [
   ("Eighteenth of September twenty twenty-three, Canada's House of Commons.", FX(type="title", kicker="18 September 2023", text="House of Commons, Ottawa")),
   ("The then Prime Minister, Justin Trudeau, made allegations of a potential link between agents of the Government of India and the killing of a Canadian citizen in British Columbia that June.", FX(type="title", kicker="The allegations", text="Made in Parliament")),
   ("India rejected them the next day, calling them absurd and motivated, and said Canada had long given space to extremists.", FX(type="quote", text="Absurd and motivated.", name="Ministry of External Affairs", role="Government of India • 19 September 2023")),
   ("Within days, India suspended visa services for Canadian citizens.", FX(type="timeline", title="How fast it fell apart", items=[["18 Sep 23", "Allegations"], ["19 Sep 23", "India rejects"], ["21 Sep 23", "Visas suspended"], ["Oct 23", "41 diplomats leave"], ["Oct 24", "Envoys withdrawn"]], active=2)),
   ("In October, India asked for parity in the number of diplomats, and Canada pulled out forty-one of its sixty-two diplomats in India.", FX(type="versus", title="Canadian diplomats in India", left=["62", "BEFORE"], right=["21", "AFTER OCT 2023"], note="41 withdrawn after India sought parity")),
   ("Visa services came back in steps over the next two months, but trust did not.", FX(type="title", kicker="November 2023", text="Visas back, trust not")),
   ("Planned trade talks were paused, and Canada called off a trade mission to India.", FX(type="title", kicker="Trade talks", text="Paused")),
   ("A year later, in October twenty twenty-four, it got worse.", FX(type="title", kicker="14 October 2024", text="It got worse")),
   ("India withdrew its High Commissioner and five other diplomats, citing their safety, as Canada moved to expel them, and India expelled six Canadian diplomats in return.", FX(type="versus", title="Diplomats sent home, October 2024", left=["6", "INDIAN"], right=["6", "CANADIAN"], note="High Commissioners of both countries among them")),
   ("For the first time in decades, neither country had a full High Commissioner in the other's capital.", FX(type="number", value=0, suffix=" ENVOYS", label="high commissioners in place", sub="October 2024 to September 2025", kicker="The low point")),
   ("Students worried about their visas, families about travel, and businesses about contracts.", FX(type="title", kicker="Who paid the price", text="Students • Families • Business")),
   ("Indians had taken about forty-one percent of Canada's new study permits in twenty twenty-two, and that share later fell below ten percent, as Canada also capped student numbers.", FX(type="versus", title="India's share of Canada's new study permits", left=["41%", "2022"], right=["<10%", "2025"], note="Canada also capped international students from 2024")),
   ("It looked like a freeze that could last for years.", FX(type="title", kicker="Late 2024", text="A deep freeze")),
   ("Then, in early twenty twenty-five, Canada changed its Prime Minister, and one phone call changed the tone.", "calgary"),
 ]),
 ch("WORLD", "Kananaskis", "The phone call", "Act four. The phone call.",
    "4", "Modi–Carney meetings in a year", ["G7 Kananaskis", "Envoys return", "Trade talks restart"], S_TURN, [
   ("Sixth of June twenty twenty-five: Mark Carney, a former central bank governor of two countries who won Canada's election in April, picks up the phone.", FX(type="title", kicker="6 June 2025", text="The phone call")),
   ("He calls Prime Minister Modi and invites him to the G7 summit in the Canadian Rockies.", "calgary"),
   ("Prime Minister Modi accepts, and on the sixteenth of June, he lands in Calgary.", ("calgary", 6)),
   ("The next day in Kananaskis, the two leaders agree on calibrated steps, starting with the early return of High Commissioners.", FX(type="timeline", title="The turn", items=[["Jun 2025", "G7 Kananaskis"], ["Sep 2025", "Envoys back"], ["Oct 2025", "New roadmap"], ["Nov 2025", "Trade talks launched"], ["Feb 2026", "Carney in India"]], active=0)),
   ("By September, both new High Commissioners had taken charge, Dinesh K Patnaik in Ottawa and Christopher Cooter in New Delhi.", FX(type="title", kicker="September 2025", text="Envoys back at work")),
   ("In October, Canada's Foreign Minister Anita Anand came to Delhi, and the two sides adopted a new roadmap.", "anand"),
   ("In November, at the G20 in Johannesburg, Prime Minister Modi and Mr Carney launched talks for a full trade agreement, called CEPA.", "g20_talk"),
   ("Their target is to more than double trade, to fifty billion US dollars, or about seventy billion Canadian dollars, by twenty thirty.", FX(type="versus", title="Two-way trade, goods and services", left=["C$30B", "2025"], right=["C$70B", "TARGET 2030"], note="Canadian dollars • about US$50 billion by 2030")),
   ("Then, in February twenty twenty-six, came a statement many had not expected.", FX(type="title", kicker="February 2026", text="Ottawa's new assessment")),
   ("Senior Canadian officials said they no longer believed India was linked to violent crimes in Canada.", FX(type="title", kicker="Canadian officials", text="No longer linked")),
   ("Canada's federal police chief has also said there were no current clandestine activities in Canada linked to the Government of India.", FX(type="title", kicker="RCMP Commissioner", text="No current activity found")),
   ("By June twenty twenty-six in Evian, the two leaders were meeting for the fourth time in less than a year.", "evian1"),
   ("But the real turning point came earlier, when Mark Carney flew to India.", "mea_door"),
   ("India's Ministry of External Affairs explained what that visit was about.", ("kumaran", 10)),
 ]),
 film("New Delhi", "The visit that reset ties", "The Ministry of External Affairs on Prime Minister Carney's visit to India.", "kumaran", 0, 64,
      "This official video shows the Ministry of External Affairs briefing on Prime Minister Carney's visit to India.",
      S_DELHI, tag="IN THEIR OWN WORDS",
      speaker={"name": "P Kumaran", "role": "Secretary (East), MEA • Briefing, 2 March 2026"}),
 ch("WORLD", "New Delhi", "Uranium and a new era", "Act five. Uranium and a new era.",
    "C$2.6 BN", "uranium deal", ["CEPA talks launched", "22 million pounds", "Defence dialogue"], S_DELHI, [
   ("Second of March twenty twenty-six, Hyderabad House in New Delhi.", "hh_walk"),
   ("Prime Minister Modi walks out with Mark Carney, the first Canadian Prime Minister on a bilateral visit to India in eight years.", "cpm_walk"),
   ("Inside, eight agreements and a string of other deals are signed.", "mea_mou"),
   ("The biggest is uranium again, but on a very different scale.", "mou_shake"),
   ("Canada's Cameco will supply about twenty-two million pounds of uranium to India from twenty twenty-seven to twenty thirty-five.", FX(type="versus", title="Canadian uranium for India", left=["7.1", "2015 DEAL"], right=["22", "2026 DEAL"], note="million pounds • 2026 deal covers 2027 to 2035")),
   ("The contract is worth two point six billion Canadian dollars.", FX(type="versus", title="Value of the uranium contract", left=["C$350M", "2015"], right=["C$2.6B", "2026"], note="Cameco and India's Department of Atomic Energy")),
   ("Prime Minister Modi called it a landmark deal for long-term uranium supply, with work together on small modular reactors.", "mygov_u"),
   ("The two sides signed the terms of reference for the trade deal, with a target to finish talks by the end of twenty twenty-six.", "mou_goyal"),
   ("They set up an India-Canada Defence Dialogue, and agreed to cooperate on critical minerals, clean energy and artificial intelligence.", FX(type="title", kicker="Also signed", text="Defence • Minerals • AI")),
   ("Thirteen new university partnerships were announced for students and researchers.", FX(type="number", value=13, suffix=" PARTNERSHIPS", label="new university partnerships", sub="Canada-India talent and innovation strategy", kicker="Education")),
   ("Companies on both sides signed commercial deals worth more than five and a half billion dollars.", FX(type="number", value=5.5, dec=1, prefix="C$", suffix=" BN", label="in commercial agreements", sub="announced during the March 2026 visit", kicker="Business")),
   ("Canada's Foreign Minister and India's External Affairs Minister exchanged the documents on stage.", "mou_anand"),
   ("Then the two leaders spoke, and Prime Minister Modi chose his words about trust carefully.", ("modi_mar", 0)),
 ]),
 film("New Delhi", "New energy, mutual trust", "Prime Minister Narendra Modi welcomes Prime Minister Carney.", "modi_mar", 0, 77,
      "This official video shows Prime Minister Narendra Modi welcoming Prime Minister Mark Carney at Hyderabad House.",
      S_DELHI, tag="IN THEIR OWN WORDS",
      speaker={"name": "Narendra Modi", "role": "Prime Minister of India • Hyderabad House, 2 March 2026"}),
 ch("WORLD", "Across Canada", "The numbers behind the reset", "Act six. The numbers behind the reset.",
    "C$30.4 BN", "two-way trade in 2025", ["Students the biggest export", "C$100 bn invested", "Goods trade dipped"], S_NUM + " ; " + S_2015, [
   ("Now look past the handshakes at what actually moves between the two countries.", "hh_talks"),
   ("Canada counts goods and services trade with India at thirty point four billion Canadian dollars in twenty twenty-five.", FX(type="number", value=30.4, dec=1, prefix="C$", suffix=" BN", label="two-way trade in 2025", sub="goods C$11.0 bn • services the rest • Global Affairs Canada", kicker="The total")),
   ("The biggest single item is not oil or machines, but education.", FX(type="title", kicker="Surprise", text="Students are the big export")),
   ("Canada's services sales to India, mostly fees and spending by Indian students, reached about fifteen billion Canadian dollars in twenty twenty-five.", FX(type="number", value=15.1, dec=1, prefix="C$", suffix=" BN", label="Canada's services exports to India, 2025", sub="driven by Indian students' fees and living costs", kicker="Education")),
   ("India's own figures show goods trade dipped by about eight percent last financial year, to just under eight billion US dollars.", FX(type="number", value=7.96, dec=2, prefix="$", suffix=" BN", label="India-Canada goods trade, 2025-26", sub="down 8.23% • Commerce Ministry data", kicker="Goods")),
   ("But Indian exports to Canada rose more than ten percent, while imports from Canada fell more than a quarter.", FX(type="title", kicker="India's goods trade with Canada, 2025-26", text="Exports up 10.6% • Imports down 26%")),
   ("India sells Canada medicines, clothes, jewellery and machinery.", FX(type="title", kicker="India sells", text="Medicines • Clothes • Machinery")),
   ("Canada sells India pulses, potash fertiliser, paper, minerals, and now uranium.", FX(type="title", kicker="Canada sells", text="Pulses • Potash • Uranium")),
   ("Canadian pension funds and investors have put more than one hundred billion Canadian dollars into Indian companies and infrastructure.", FX(type="number", value=100, prefix="C$", suffix=" BN+", label="Canadian portfolio investment in India", sub="pension funds and investors • MEA", kicker="Money in India")),
   ("Some of that money sits in Indian highways and clean energy projects that people use every day.", FX(type="title", kicker="Close to home", text="Highways • Clean energy")),
   ("And for families, the numbers are personal: nearly four lakh students, and close to three million people of Indian roots in Canada.", FX(type="title", kicker="For families", text="Students • Visas • Visits")),
   ("A trade deal could cut duties, ease work visas and open services markets on both sides.", FX(type="title", kicker="What CEPA could change", text="Duties • Visas • Services")),
   ("Canada's Prime Minister explained why he wants it, in his own words.", "carney_walk"),
 ]),
 film("New Delhi", "A new era", "Prime Minister Mark Carney on the Canada-India partnership.", "carney", 0, 37,
      "This official video shows Prime Minister Mark Carney describing the renewed Canada-India partnership.",
      S_DELHI, tag="IN THEIR OWN WORDS",
      speaker={"name": "Mark Carney", "role": "Prime Minister of Canada • 3 March 2026"}),
 ch("WORLD", "Toronto and Ottawa", "What happens in Ottawa", "Act seven. What happens in Ottawa.",
    "12 DEC", "talks in Ottawa", ["Protests outside", "Trade deal close", "What it means for you"], S_NEXT + " ; " + S_VISIT, [
   ("Tomorrow evening in Toronto, Indian families will gather to welcome their Prime Minister.", "evian_cpm"),
   ("Outside, groups including Sikhs for Justice have announced protests, and some critics in Canada say the reset puts trade ahead of their concerns.", FX(type="title", kicker="The objections", text="Protests and criticism")),
   ("Mr Carney has kept his schedule to the official talks in Ottawa.", "evian1"),
   ("India's position has not changed: its concern is extremism and violence aimed at India from Canadian soil.", FX(type="title", kicker="India's position", text="Act against extremism")),
   ("In New Delhi in March, Prime Minister Modi said terrorism, extremism and radicalisation are serious and shared challenges.", "hh_press"),
   ("The National Security Advisers have since met three times, and both sides are working on terrorism and transnational crime.", FX(type="number", value=3, suffix=" MEETINGS", label="of the National Security Advisers", sub="since the March 2026 visit • MEA", kicker="Security")),
   ("On Saturday in Ottawa, the main question is the trade deal.", FX(type="title", kicker="12 December", text="The big question: CEPA")),
   ("Foreign Secretary Vikram Misri told a parliamentary committee this week that talks have made very significant progress, but that it is too early to promise an announcement.", FX(type="quote", text="Very significant progress.", name="Vikram Misri", role="Foreign Secretary • Parliamentary committee, 7 December 2026")),
   ("The deadline the two leaders set themselves is the end of this month.", FX(type="timeline", title="The deadline", items=[["Nov 2025", "Talks launched"], ["Mar 2026", "Terms signed"], ["12 Dec 2026", "Ottawa summit"], ["31 Dec 2026", "Target to conclude"]], active=2)),
   ("If it is signed, students, workers, farmers and companies on both sides will feel it first.", "hh_lawn"),
   ("If it slips, the uranium, the investment and the security talks still carry the relationship forward.", "mea_rb"),
   ("From the lowest point in decades to a summit in Ottawa, it has taken just over two years.", FX(type="versus", title="India and Canada", left=["0", "ENVOYS, 2024"], right=["4", "MEETINGS"], note="four leaders' meetings in a year • now a visit to Ottawa")),
   ("Prime Minister Modi lands in Toronto tomorrow, and this channel will bring you what is decided in Ottawa the day it happens.", "hh_walk"),
 ]),
]

if __name__ == "__main__":
    d = feature(14, "india_canada", "India and Canada: from rupture to reset", "VNN Special",
                "Tomorrow, an Indian Prime Minister lands in Canada on the first bilateral visit in eleven years. Two years ago, the two countries had sent each other's top diplomats home. In this VNN Special: how a broken friendship was rebuilt, what is on the table in Ottawa, and what it means for nearly three million Indians in Canada and for you.",
                CH, MEDIA, youtube={
                    'title': "PM Modi Canada Visit Explained: How India and Canada Went From Rupture to Reset | VNN Special",
                    'hook': "FROM RUPTURE TO RESET", 'hook2': 'TORONTO • OTTAWA • CEPA',
                    'first': "PM Modi's Canada visit (Toronto 11 Dec, Ottawa 12 Dec 2026) explained: the first bilateral visit in 11 years, how India-Canada ties broke in 2023-24 and were rebuilt with Mark Carney, the C$2.6 billion uranium deal, the CEPA trade deal, students and the diaspora.",
                    'tags': ['PM Modi Canada visit', 'Modi Carney', 'India Canada relations', 'India Canada reset', 'Mark Carney India', 'India Canada CEPA', 'India Canada trade deal', 'Modi Toronto', 'Modi Ottawa', 'uranium deal Canada India', 'Indian students Canada', 'Indian diaspora Canada', 'MEA briefing', 'India Canada news'],
                    'hashtags': ['#ModiInCanada', '#IndiaCanada', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'World',
                    'trend_signal': "YouTube search, this week, by views (10 Dec 2026): ANI Carney 'share stage with PM Modi?' 381K/1 d (+105K); StudyIQ 'Why is India demanding $100 billion from Canada?' 229K/22 h; Aaj Tak PM Modi Canada Visit 171K/2 d; CPAC Carney on Modi's Toronto rally 148K/2 d; Palki Sharma 'How India and Canada Rebuilt Their Relationship' 136K/2 d; Ankit Sir Clips 104K/1 d"})
    d["feature"].update(made="10 Dec 2026", facts_as_of="10 Dec 2026 (before the visit: Toronto 11 Dec, Ottawa talks 12 Dec; CEPA not yet concluded)", look="special-v3")
    json.dump(d, open(__file__.replace("src_14_india_canada.py", "14_india_canada.json"), "w"), ensure_ascii=False, indent=1)
