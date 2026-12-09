"""VNN Special 13 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: the 8th Central Pay Commission – the number about 1.17 crore central government employees and pensioners are waiting
for. Announced 16 Jan 2025 (PM approved; Ashwini Vaishnaw's briefing), Terms of Reference approved 28 Oct 2025, constituted
3 Nov 2025 (Justice Ranjana Prakash Desai, Prof Pulak Ghosh, Pankaj Jain; 18 months, interim reports allowed); the 79-year
history of pay commissions (minimum pay Rs 55 to Rs 18,000), the 7th CPC (fitment 2.57, Rs 7,000 -> 18,000, Rs 1,02,100 cr in
2016-17); the consultation (8cpc.gov.in, MyGov questionnaire, memoranda; NC-JCM staff side's 3.833 / Rs 69,000 / 6% ask);
the DA bridge (60 -> 63% from 1 Jul 2026, cabinet 28 Oct 2026, Rs 10,016 cr a year; no proposal to merge DA); the pensioners'
worry (Validation of CCS Pension Rules in the Finance Act 2025; MoS Finance Pankaj Chaudhary's reply; Forum of Civil Pensioners'
memorandum 25 Nov 2026; Supreme Court notice on retired IPS officers' plea); what next (report due ~May 2027, Government
decision on the date, states follow). Facts as of 9 Dec 2026. Estimates of the fitment factor are NOT official and are said so.

Trend signal (9 Dec 2026, YouTube search, this week, sorted by views, "8th pay commission"): Adda247 '8th Pay Commission Latest
News: जनवरी 2027 में Salary Hike होगी? DA Increase का बड़ा Update' 690K/3 d; TV9 Bharatvarsh 'Pension Update: 1 जनवरी 2026 से
पहले रिटायर हुए कर्मचारियों को भी मिलेगा फायदा?' 437K/4 d; NBT 'Fitment Factor … Sharad Kohli Analysis' 429K/2 d; TV9 Bharatvarsh
'2027 में DA Merge पर शिव गोपाल मिश्रा का बड़ा बयान' 419K/5 d; Sainik Welfare News 'पुराने पेंशनर्स सुप्रीम कोर्ट से बड़ी Update'
299K/3 d; Jagran Business 'फरवरी में हो सकता है बड़ा एलान?' 231K/2 d; Sainik Jeevan 174K/6 d (≈2.7M views in the top 7 this week).
Bigger this week but not chosen: Delimitation (Special 10), Gukesh–Sindarov World Championship (game 12 stream 3.6M; title
still open – games 13/14 on 10/11 Dec), Thirupparankundram temple row (communal angle – avoided), Arunachal–China land report
(sensitive), Ramayana box office (film).

Official voices: Union Minister Ashwini Vaishnaw at the Cabinet briefing announcing the 8th CPC (16 Jan 2025, his own X video),
the briefing on the Terms of Reference with the official ToR slide (28 Oct 2025, his own X video), and the DA/DR briefing with the
official slide (28 Oct 2026, All India Radio News X video). Quote cards: Pankaj Chaudhary (Parliament), Ashwini Vaishnaw.
Clips listened to (speech-to-text) and checked frame by frame: the briefings are mostly in Hindi with English at the end of the
Jan 2025 clip (35–57 s); the ToR and DA slides on screen carry the facts in English. No stock shots – official photos/videos and
VNN graphics only."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
PIB_P = "PIB India (X) • File photo"
DOPPW_P = "DoPPW India (X) • File photo"
POST_P = "India Post (X) • File photo"
MEDIA = {
    # Ashwini Vaishnaw (X) 16 Jan 2025 'PM @narendramodi Ji has approved the 8th Central Pay Commission…' (57.6 s; frames checked):
    # 0–50 s minister at the podium in a split screen with a 'Wishing you Happy Sankranti' slide, 51–57 s full frame at the podium.
    # Speech: Hindi to ~35 s (PM approved the 8th CPC; seven pay commissions since 1947; 7th CPC from 2016, term ends 2026),
    # English 35–57 s ('…well before the completion of the period of the seventh pay commission … massive consultation …')
    "vj16": {"image": V.format("amplify_video/1879837393626546177/vid/avc1/1280x720/kvBpObF8GiAIgndB.mp4"), "credit": "Ashwini Vaishnaw (X) • Cabinet briefing video"},
    # Ashwini Vaishnaw (X) 28 Oct 2025 'Cabinet approved Terms of Reference of 8th Central Pay Commission' (118 s): 0–8 s title card
    # '8th Pay Commission' + Kartavya Bhavan photo, 9–89 s minister at the podium beside the official slide (Jan 2025 announcement,
    # ToR approved, consultations with ministries/states/JCM staff side, 18 months, ~50 lakh employees + ~69 lakh pensioners),
    # 90–118 s slide 'Composition': Justice Ranjana Prakash Desai, Prof Pulak Ghosh, Pankaj Jain. Speech in Hindi.
    "vjtor": {"image": V.format("amplify_video/1983126826265227264/vid/avc1/1920x1080/9efSX8Kh1BjFcduz.mp4"), "credit": "Ashwini Vaishnaw (X) • Cabinet briefing video"},
    # All India Radio News (X) 28 Oct 2026 'Cabinet approves 3% increase in DA … and DR' (63 s): 0–15 s 'Dearness Allowance/
    # Dearness Relief' title with Kartavya Bhavan photos, 16–63 s the official slide (DA/DR 60 to 63% from 1 Jul 2026, 7th CPC
    # formula, Rs 10,016 cr a year, ~48 lakh employees + 68 lakh pensioners) with Ashwini Vaishnaw in an inset; Hindi speech
    "airda": {"image": V.format("amplify_video/2115385341976981504/vid/avc1/1918x1056/zxQPpDrdYrjsGJ3R.mp4"), "credit": "All India Radio News (X) • Cabinet briefing video"},
    # PIB India (X) 28 Oct 2026 DA explainer video (61 s, music only): 0–15 s Kartavya Bhavan photos, 16–61 s the DA/DR slide
    "pibda": {"image": V.format("amplify_video/2115391769282220032/vid/avc1/1920x1080/temYK-W_OjonuXrW.mp4"), "credit": "PIB India (X) • File video"},
    # Official cards / slides
    "tor_card": {"image": X.format("G4V8hlFWgAAvb4b"), "credit": "Ministry of Finance (X) • File photo", "textimg": True},
    "da_card": {"image": X.format("HVtu0kabUAA-Gvd"), "credit": "Ministry of Information and Broadcasting (X) • File photo", "textimg": True},
    "da_slide": {"image": X.format("HVtZHZeacAAAOIu"), "credit": "All India Radio News (X) • File photo", "textimg": True},
    "da_pm": {"image": X.format("HVtfvCsagAAu0bW"), "credit": PIB_P + " • Narendra Modi", "textimg": True},
    # PIB India (X) 5 Aug 2025: Government Employees National Confederation delegation meets MoS Dr Jitendra Singh (service matters)
    "genc": {"image": X.format("GxlkPHzbEAAtOy_"), "credit": PIB_P},
    "genc2": {"image": X.format("GxlkP4MakAA-l-Y"), "credit": PIB_P},
    # PIB India (X) Feb 2026: PM Narendra Modi at the inauguration of Seva Teerth and Kartavya Bhavan (new Central Secretariat)
    "kb_pm": {"image": X.format("HBGLx7lakAQ1X3n"), "credit": PIB_P + " • Narendra Modi"},
    # Department of Pension & Pensioners' Welfare (X), Nov 2026: Digital Life Certificate Campaign 5 – face authentication at home
    "dlc_home": {"image": X.format("HYHSEDgbIAALg4t"), "credit": DOPPW_P},
    "dlc_home2": {"image": X.format("HYHSE-2a8AAm9Tq"), "credit": DOPPW_P},
    "dlc_home3": {"image": X.format("HYHSGPNbAAAc19O"), "credit": DOPPW_P},
    "dlc_bed": {"image": X.format("HW_anl4a0AAw09t"), "credit": DOPPW_P},
    "dlc_camp": {"image": X.format("HWMBnQIasAAMlSs"), "credit": DOPPW_P},
    "dlc_event": {"image": X.format("HW_-NzKaIAAQxPL"), "credit": DOPPW_P},
    "dlc_notice": {"image": X.format("HV4E9FWaoAE3agb"), "credit": DOPPW_P, "textimg": True},
    # India Post (X), 2026: post office staff at the counter, a branch postmaster on his rounds, a delivery in a village
    "post_counter": {"image": X.format("HKMAKEwbIAAxjwd"), "credit": POST_P},
    "post_desk": {"image": X.format("HKMAJzdbUAAdUlT"), "credit": POST_P},
    "post_village": {"image": X.format("HY0vWVtaEAAuezI"), "credit": POST_P},
    "post_deliver": {"image": X.format("HY0vYpFaUAAoDbG"), "credit": POST_P},
    # Ministry of Railways (X) Mar 2025: women loco pilots in the cab (official card)
    "rail_women": {"image": X.format("GlgUToRXcAALKC-"), "credit": "Ministry of Railways (X) • File photo", "textimg": True},
    # Indian Army ADGPI (X): soldiers at a war memorial ceremony
    "army": {"image": X.format("HMIT2ZLaEAAYdBT"), "credit": "Indian Army ADGPI (X) • File photo"},
}

def FX(**k): return {"fx": k}

S_NOW = ("PIB 28 Oct 2026 / MIB (X) and All India Radio News (X) 28 Oct 2026 (Cabinet: DA/DR 60% -> 63% from 1 Jul 2026; Rs 10,016.10 "
         "crore a year; 48.54 lakh employees, 68.71 lakh pensioners; Ashwini Vaishnaw: 'Diwali gift') ; PSU Watch 28 Oct 2026 (Rs 50,000 "
         "basic -> +Rs 1,500; Rs 25,000 pension -> +Rs 750) ; PSU Connect 5-6 Dec 2026 (8th CPC report not yet submitted; due ~3 May 2027)")
S_ANN = ("PIB India (X) 16 Jan 2025 (PM approves setup of the 8th CPC; 'Since 1947, seven Pay Commissions have been constituted') ; "
         "Ashwini Vaishnaw (X) 16 Jan 2025 (video) ; Business Today 16 Jan 2025 (Vaishnaw: 'Prime Minister has approved the 8th Central "
         "Pay Commission…'; 50 lakh employees, ~65 lakh pensioners; 7th CPC term ends 31 Dec 2025)")
S_HIST = ("PIB / PMIndia 29 Jun 2016 (Cabinet approves 7th CPC: effective 1 Jan 2016; minimum pay Rs 7,000 -> 18,000; fitment factor 2.57; "
          "at least 14.29% rise; Rs 1,02,100 crore in 2016-17 + Rs 12,133 crore arrears; 47 lakh employees, 53 lakh pensioners incl. "
          "14 lakh + 18 lakh from defence; gratuity Rs 10 -> 20 lakh; 19 months' delay after the 5th CPC, 32 after the 6th) ; "
          "Ministry of Finance (X) 19 Nov 2015 (Justice A K Mathur submits the 7th CPC report) ; Angel One / NewsKarnataka 2026 "
          "(1st CPC 1946 Rs 55 … 4th Rs 750, 5th Rs 2,550, 6th Rs 7,000, 7th Rs 18,000)")
S_TOR = ("PIB 28 Oct 2025 'Cabinet approves Terms of Reference of 8th Central Pay Commission' (temporary body: Chairperson, part-time "
         "Member, Member-Secretary; 18 months; interim reports; five considerations: economic conditions and fiscal prudence, resources "
         "for development and welfare, unfunded cost of non-contributory pensions, impact on State finances, CPSU and private-sector "
         "pay; effect normally expected from 1 Jan 2026) ; Ashwini Vaishnaw (X) 28 Oct 2025 (~50 lakh employees, ~69 lakh pensioners; "
         "composition slide: Justice Ranjana Prakash Desai, Prof Pulak Ghosh, Pankaj Jain) ; Swarajya 9 Dec 2025 (Pankaj Chaudhary, "
         "Lok Sabha: constituted, ToR notified 3 Nov 2025, 50.14 lakh employees, implementation date 'shall be decided by the "
         "government')")
S_ASK = ("GConnect 8th CPC timeline (8cpc.gov.in live Feb 2026; 18-question MyGov questionnaire to 16 Mar; memoranda portal 5 Mar to "
         "30 Apr; NC-JCM asks for more time) ; Angel One (questionnaire extended to 31 Mar 2026) ; Business Today 15 Apr 2026 (NC-JCM "
         "staff side memorandum 14 Apr 2026: fitment factor 3.833, minimum pay Rs 69,000, increment 3% -> 6%, family unit 3 -> 5; "
         "confirmed by Shiv Gopal Mishra) ; Business Today 1 May 2026 (deadline for some memoranda 31 May) ; PIB India (X) 5 Aug 2025 "
         "(employees' confederation meets Dr Jitendra Singh)")
S_DA = (S_NOW + " ; Business Today 18 Apr 2026 (2% DA hike to 60% from Jan 2026) ; Swarajya 9 Dec 2025 / PSU Connect Dec 2026 (Lok "
        "Sabha: 'no proposal' to merge DA with basic pay)")
S_PEN = ("PIB 26 Mar 2025 (Validation of CCS (Pension) Rules … passed in Lok Sabha as part of the Finance Bill on 25 Mar 2025) ; Upstox "
         "7 Dec 2026 (MoS Finance Pankaj Chaudhary, Parliament, Feb 2026: Part-IV of the Finance Act 2025 'does not alter or change "
         "existing Civil or Defence pensions'; Forum of Civil Pensioners' Associations memorandum to the PM 25 Nov 2026 and dharna at "
         "Eastern Court) ; LiveLaw / LawBeat 2025 (Supreme Court notice on the retired IPS officers' forum plea) ; DoPPW (X) Nov 2026 "
         "(Digital Life Certificate Campaign 5, 1-30 Nov 2026) ; dnpindia 24 Nov 2026 (Shiv Gopal Mishra: pre-2026 retirees should get "
         "the benefit; interim relief if delayed)")
S_NEXT = ("PIB 28 Oct 2025 (18 months, interim reports, States usually adopt with modifications, effect normally from 1 Jan 2026) ; "
          "PSU Connect 5-6 Dec 2026 (report due ~May 2027; after the report the Government examines it, Cabinet approves, notification "
          "follows; analysts' estimates are not official) ; PMIndia 29 Jun 2016 (7th CPC: report Nov 2015, Cabinet Jun 2016, effect "
          "1 Jan 2016, arrears paid) ; dnpindia 24 Nov 2026 (Shiv Gopal Mishra doubts the 18-month timeline)")

CH = [
 ch("INDIA", "New Delhi", "The number everyone is waiting for", "Act one. The number everyone is waiting for.",
    "1.17 CR", "employees and pensioners", ["DA now 63%", "Commission at work", "Report due 2027"], S_NOW + " ; " + S_TOR, [
   ("Twenty-eighth of October, New Delhi, and the Union Cabinet has just made a decision that lands in more than one crore homes.", "airda"),
   ("Union Minister Ashwini Vaishnaw calls it a Diwali gift for central government employees and pensioners.", ("airda", 20)),
   ("Their dearness allowance goes up by three points, from sixty to sixty-three percent of basic pay.", FX(type="versus", title="Dearness allowance", left=["60%", "UNTIL JUNE 2026"], right=["63%", "FROM 1 JULY 2026"], note="of basic pay • dearness relief for pensioners rises the same")),
   ("It reaches about forty-eight and a half lakh serving employees and nearly sixty-nine lakh pensioners.", FX(type="title", kicker="48.5 lakh employees", text="+ 68.7 lakh pensioners")),
   ("Together, that is about one crore seventeen lakh people, and behind each of them, a family.", FX(type="number", value=117, suffix=" LAKH", label="employees and pensioners", sub="about 1.17 crore • plus their families", kicker="Who is waiting")),
   ("That small step alone costs the government about ten thousand crore rupees every single year.", FX(type="number", value=10016, suffix=" CR", label="rupees a year for the 3-point rise", sub="Union Cabinet, 28 October 2026", kicker="The bill")),
   ("But inside every one of those homes, from a railway colony to an army quarter, the real question is not about three points.", "post_counter"),
   ("It is about a single number that will reset their salary or pension for the next ten years.", FX(type="title", kicker="The real question", text="The fitment factor")),
   ("That number will come from the 8th Central Pay Commission, a three-member body headed by a former Supreme Court judge.", "tor_card"),
   ("The commission has not given its report yet, and the government has not announced a single new pay figure.", FX(type="title", kicker="As of today", text="No new pay figure yet")),
   ("Yet this week alone, videos asking about it have been watched by millions of people across India, in Hindi, English and almost every other language.", "post_desk"),
   ("From the postman in a village to the soldier on the border, everyone wants to know the same thing.", "post_village"),
   ("When will it come, how much will it be, and will it reach those who have already retired?", FX(type="title", kicker="Three questions", text="When? How much? Who?")),
   ("It all began with a short announcement in January twenty twenty-five, in the minister's own words.", ("vj16", 51)),
 ]),
 film("New Delhi", "The announcement", "Ashwini Vaishnaw announces the 8th Central Pay Commission.", "vj16", 0, 57,
      "This official video shows Union Minister Ashwini Vaishnaw announcing that the Prime Minister has approved the 8th Central Pay Commission.",
      S_ANN, tag="IN THEIR OWN WORDS",
      speaker={"name": "Ashwini Vaishnaw", "role": "Union Minister • Cabinet briefing, 16 January 2025"}),
 ch("INDIA", "New Delhi", "Seventy-nine years, seven commissions", "Act two. Seventy-nine years, seven commissions.",
    "2.57", "the 7th Pay Commission's multiplier", ["First commission 1946", "Rs 55 to Rs 18,000", "Every ten years"], S_ANN + " ; " + S_HIST, [
   ("That announcement continued a tradition that is older than the Republic itself, and older than most of the people now waiting for it.", "kb_pm"),
   ("The first pay commission was set up in nineteen forty-six, a year before independence.", FX(type="title", kicker="1946", text="The first pay commission")),
   ("Since then, India has set one up roughly once every ten years, seven in all before this one.", FX(type="number", value=7, suffix=" COMMISSIONS", label="since 1946", sub="the 8th was announced in January 2025", kicker="Tradition")),
   ("Look at how far the lowest basic pay of a central government employee has travelled through those decades.", FX(type="timeline", title="Lowest basic pay, rupees a month", items=[["1946", "Rs 55"], ["1983", "Rs 750"], ["1994", "Rs 2,550"], ["2006", "Rs 7,000"], ["2014", "Rs 18,000"]], active=4)),
   ("From fifty-five rupees a month after the first commission, to eighteen thousand rupees today.", FX(type="versus", title="Lowest basic pay", left=["Rs 55", "1ST COMMISSION"], right=["18,000", "7TH COMMISSION"], note="rupees a month")),
   ("The seventh commission was headed by Justice A K Mathur and gave its report in November twenty fifteen.", FX(type="title", kicker="7th Pay Commission", text="Justice A K Mathur")),
   ("In June twenty sixteen, the Union Cabinet chaired by Prime Minister Narendra Modi approved it, with effect from the first of January twenty sixteen.", "da_pm"),
   ("Its key number was two point five seven, the multiplier now called the fitment factor.", FX(type="number", value=2.57, dec=2, suffix="x", label="the 7th Pay Commission's fitment factor", sub="old basic pay x 2.57 = new basic pay", kicker="The multiplier")),
   ("Multiply the old basic pay of seven thousand rupees by two point five seven, and you get about eighteen thousand.", FX(type="versus", title="The lowest basic pay in 2016", left=["7,000", "6TH CPC"], right=["18,000", "7TH CPC"], note="rupees a month • 7,000 x 2.57 = about 18,000")),
   ("Salaries and pensions rose by at least fourteen point two nine percent on the day of the switch.", FX(type="number", value=14.29, dec=2, suffix="%", label="minimum rise on 1 January 2016", sub="after counting the DA already paid", kicker="Day one")),
   ("In its first year, the change cost the government more than one lakh two thousand crore rupees.", FX(type="number", value=1.02, dec=2, suffix=" LAKH CR", label="rupees in 2016-17", sub="plus Rs 12,133 crore in arrears", kicker="The cost")),
   ("It reached forty-seven lakh employees and fifty-three lakh pensioners, including thirty-two lakh from the defence forces.", "army"),
   ("And it came faster than before: the fifth commission's pay took nineteen months to arrive, and the sixth took thirty-two.", FX(type="versus", title="Delay after the due date", left=["32", "MONTHS, 6TH CPC"], right=["6", "MONTHS, 7TH CPC"], note="the 5th commission's pay took 19 months")),
   ("Ten years on, the clock has run out, and the rulebook for the eighth was written in October twenty twenty-five.", "vjtor"),
 ]),
 ch("INDIA", "New Delhi", "The rulebook", "Act three. The rulebook.",
    "18", "months to report", ["Ex-Supreme Court judge", "Five considerations", "Interim reports allowed"], S_TOR, [
   ("On the twenty-eighth of October twenty twenty-five, the Cabinet approved the commission's terms of reference.", ("vjtor", 0)),
   ("The Finance Ministry formally set it up through a resolution on the third of November.", "tor_card"),
   ("It is a temporary body with only three members, and a small staff of its own, working out of an office in New Delhi.", FX(type="number", value=3, suffix=" MEMBERS", label="a temporary body", sub="Chairperson • part-time Member • Member-Secretary", kicker="Small team")),
   ("Its chairperson is Justice Ranjana Prakash Desai, a former judge of the Supreme Court of India.", ("vjtor", 92)),
   ("With her are Professor Pulak Ghosh of IIM Bangalore, and Pankaj Jain as member-secretary.", ("vjtor", 100)),
   ("It has eighteen months from its constitution to make its recommendations, which takes it to about May twenty twenty-seven.", FX(type="timeline", title="The commission's clock", items=[["Jan 2025", "Announced"], ["Oct 2025", "Terms approved"], ["Nov 2025", "Constituted"], ["2026", "Consultation"], ["~May 2027", "Report due"]], active=3)),
   ("It can also send interim reports on any matter as soon as it is decided.", FX(type="title", kicker="Allowed", text="Interim reports")),
   ("Its terms cover about fifty lakh central government employees and about sixty-nine lakh pensioners.", FX(type="title", kicker="About 50 lakh employees", text="+ about 69 lakh pensioners")),
   ("And before it writes a single number, it has been asked to keep five things in mind.", FX(type="title", kicker="The terms", text="Five things to weigh")),
   ("First, the economy and the need for fiscal prudence, and second, money left over for development and welfare.", FX(type="timeline", title="The five considerations", items=[["1", "Economy, fiscal prudence"], ["2", "Money for development"], ["3", "Unfunded pension cost"], ["4", "States' finances"], ["5", "PSU and private pay"]], active=1)),
   ("Third, the unfunded cost of old pension schemes where employees never paid a contribution.", FX(type="title", kicker="Third", text="The unfunded pension bill")),
   ("Fourth, the states, which usually adopt the commission's pay, with changes, for their own staff.", FX(type="title", kicker="Fourth", text="The states follow")),
   ("And fifth, what public sector companies and private employers pay for similar work.", "genc"),
   ("Here is the minister explaining the decision, with the official terms on the screen beside him.", ("vjtor", 12)),
 ]),
 film("New Delhi", "The terms of reference", "Ashwini Vaishnaw on the 8th Pay Commission's terms of reference.", "vjtor", 0, 115,
      "This official video shows Union Minister Ashwini Vaishnaw explaining the terms of reference of the 8th Central Pay Commission.",
      S_TOR, tag="IN THEIR OWN WORDS",
      speaker={"name": "Ashwini Vaishnaw", "role": "Union Minister • Cabinet briefing, 28 October 2025"}),
 ch("INDIA", "New Delhi", "Eighteen questions, thousands of demands", "Act four. Eighteen questions, thousands of demands.",
    "3.83", "fitment factor the staff side asks for", ["Questionnaire on MyGov", "Rs 69,000 asked", "Not yet decided"], S_ASK, [
   ("In February twenty twenty-six, the commission opened its own website and began to listen.", FX(type="title", kicker="February 2026", text="The commission listens")),
   ("Anyone could answer an eighteen-question survey on the MyGov portal, and the deadline was later stretched to the end of March.", FX(type="number", value=18, suffix=" QUESTIONS", label="on the MyGov portal", sub="open to employees, pensioners and the public", kicker="Survey")),
   ("Unions, associations and individuals sent detailed memoranda through an online portal until the end of April.", "post_desk"),
   ("Employee groups also met ministers in person to put their case on pay, promotions, allowances and service conditions.", "genc2"),
   ("The biggest single voice is the staff side of the National Council of the Joint Consultative Machinery, the official forum of the employees.", "genc"),
   ("In April, it sent its demands, and its secretary, Shiv Gopal Mishra, confirmed them.", FX(type="title", kicker="April 2026", text="The staff side's charter")),
   ("It asks for a fitment factor of about three point eight three.", FX(type="versus", title="The fitment factor", left=["2.57", "7TH CPC"], right=["3.83", "STAFF SIDE ASKS"], note="a demand, not a decision")),
   ("That would lift the lowest basic pay from eighteen thousand to about sixty-nine thousand rupees a month.", FX(type="versus", title="Lowest basic pay asked for", left=["18,000", "TODAY"], right=["69,000", "DEMANDED"], note="rupees a month • NC-JCM staff side, April 2026")),
   ("It also wants the yearly increment doubled, from three to six percent.", FX(type="versus", title="Annual increment", left=["3%", "TODAY"], right=["6%", "DEMANDED"], note="NC-JCM staff side memorandum")),
   ("And it wants pay to be worked out for a family of five, with dependent parents, instead of three.", FX(type="versus", title="The family unit used to set pay", left=["3", "TODAY"], right=["5", "DEMANDED"], note="members • including dependent parents")),
   ("Behind those numbers are lakhs of workers at post office counters, railway cabs and government offices.", "rail_women"),
   ("But a demand is not a decision, and no official figure has been set for any of these.", FX(type="title", kicker="Remember", text="A demand, not a decision")),
   ("Some market analysts have published their own guesses, far below the unions' ask, but none of them has seen the report.", FX(type="title", kicker="Estimates", text="Not official")),
   ("Meanwhile, prices keep rising, and the government uses another tool to protect pay while the commission works.", "da_slide"),
 ]),
 ch("INDIA", "New Delhi", "The bridge called DA", "Act five. The bridge called DA.",
    "63%", "dearness allowance from July 2026", ["Twice a year", "Rs 10,016 crore", "No merger proposal"], S_DA, [
   ("That tool is the dearness allowance, the DA, and for pensioners, dearness relief.", "da_card"),
   ("It is a percentage of basic pay that is raised to keep up with the cost of living.", FX(type="title", kicker="What is DA?", text="Pay that tracks prices")),
   ("Under the seventh commission's formula, it is usually revised twice a year, from January and from July.", FX(type="timeline", title="How DA moved in 2026", items=[["Jan 2026", "58% to 60%"], ["Jul 2026", "60% to 63%"], ["Oct 2026", "Cabinet approves"], ["Next", "From January 2027"]], active=2)),
   ("In April, the Cabinet raised it by two points to sixty percent from January.", FX(type="versus", title="DA from January 2026", left=["58%", "BEFORE"], right=["60%", "AFTER"], note="Cabinet, April 2026")),
   ("In October came three more points, to sixty-three percent from the first of July, with arrears.", FX(type="versus", title="DA from July 2026", left=["60%", "BEFORE"], right=["63%", "AFTER"], note="arrears from 1 July 2026")),
   ("So what does that three-point rise actually mean in your pocket at the end of the month?", FX(type="title", kicker="In rupees", text="What it means for you")),
   ("On a basic pay of fifty thousand rupees, the rise adds fifteen hundred rupees every month.", FX(type="number", value=1500, prefix="Rs ", label="more a month on Rs 50,000 basic pay", sub="3 points of DA", kicker="Employee")),
   ("On a basic pension of twenty-five thousand rupees, dearness relief adds seven hundred and fifty rupees a month.", FX(type="number", value=750, prefix="Rs ", label="more a month on Rs 25,000 basic pension", sub="3 points of dearness relief", kicker="Pensioner")),
   ("For the whole country, that is about ten thousand crore rupees a year.", FX(type="number", value=10016, suffix=" CR", label="rupees a year", sub="DA + DR together", kicker="Total")),
   ("Some unions want this DA merged into basic pay as interim relief until the new pay arrives.", "genc2"),
   ("The government has told Parliament that there is no such proposal.", FX(type="title", kicker="Government in Parliament", text="No proposal to merge DA")),
   ("Sixty-three percent of DA also shows how far prices have travelled since the last pay reset in twenty sixteen.", FX(type="ring", value=63, suffix="%", label="DA on basic pay", sub="from 0% at the 7th CPC reset in 2016", kicker="Ten years of prices")),
   ("When a new pay commission's scale arrives, DA usually starts again from zero on the new, higher basic pay.", FX(type="title", kicker="At the next reset", text="DA starts again")),
   ("Here is how the government announced the latest increase, with the official figures on the screen.", ("airda", 16)),
 ]),
 film("New Delhi", "The Diwali decision", "Cabinet raises DA and DR to sixty-three percent.", "airda", 0, 63,
      "This official video shows the Cabinet decision raising dearness allowance and dearness relief to sixty-three percent.",
      S_DA, tag="OFFICIAL FILM",
      speaker={"name": "Ashwini Vaishnaw", "role": "Union Minister • Cabinet briefing, 28 October 2026"}),
 ch("INDIA", "Across India", "The pensioners' question", "Act six. The pensioners' question.",
    "69 LAKH", "central government pensioners", ["Finance Act 2025", "Government: no change", "Supreme Court notice"], S_PEN, [
   ("Picture a retired couple at home, as an official holds up a phone to scan the pensioner's face.", "dlc_home"),
   ("Every November, central government pensioners must prove they are alive to keep their pension coming, and many of them are well past eighty.", "dlc_home2"),
   ("This year, a nationwide digital life certificate campaign ran from the first to the thirtieth of November, even reaching bedsides.", "dlc_bed"),
   ("For these sixty-nine lakh pensioners, the pay commission matters just as much as it does for serving staff.", FX(type="number", value=69, suffix=" LAKH", label="central government pensioners", sub="including family pensioners", kicker="Retired")),
   ("And many of them have one worry: will people who retired before twenty twenty-six get the same revision?", "dlc_camp"),
   ("The worry comes from a law passed in March twenty twenty-five, as part of that year's Finance Act.", FX(type="title", kicker="March 2025", text="Pension rules validated")),
   ("It validated the existing pension rules, which allow distinctions among pensioners based on the date of retirement.", "dlc_event"),
   ("Pensioners' groups say this could revive an old divide that the Supreme Court struck down in nineteen eighty-three.", FX(type="title", kicker="1983", text="The Nakara judgement")),
   ("The government's answer, given in Parliament by Minister of State for Finance Pankaj Chaudhary, is that nothing changes.", FX(type="quote", text="… does not alter or change existing Civil or Defence pensions.", name="Pankaj Chaudhary", role="Minister of State for Finance • Parliament, February 2026")),
   ("He said pension revisions follow general orders that the central government issues after it accepts a pay commission's recommendations.", "tor_card"),
   ("Still, the Forum of Civil Pensioners' Associations wrote to the Prime Minister on the twenty-fifth of November, asking for the law's repeal.", FX(type="title", kicker="25 November 2026", text="Pensioners write to the PM")),
   ("A forum of retired IPS officers has also gone to the Supreme Court, which has asked the government to respond.", FX(type="title", kicker="In court", text="Notice to the Centre")),
   ("Staff leader Shiv Gopal Mishra says those who retired before twenty twenty-six must also get the benefit.", "genc"),
   ("So when could the new pay and pension actually arrive, and what could it mean for your family?", "dlc_home3"),
 ]),
 ch("INDIA", "New Delhi", "What it means for you", "Act seven. What it means for you.",
    "~MAY 2027", "report due", ["Effect normally 1 Jan 2026", "Arrears likely", "States follow"], S_NEXT + " ; " + S_TOR + " ; " + S_HIST, [
   ("So here is the road ahead, step by step, as the government's own rules describe it.", FX(type="timeline", title="The road to new pay", items=[["~May 2027", "Report due"], ["Then", "Government examines"], ["Then", "Cabinet decides"], ["Then", "Notification"], ["Then", "New pay + arrears"]], active=0)),
   ("The commission's report is due by about May twenty twenty-seven, unless it sends interim reports earlier.", "tor_card"),
   ("Then the government examines it, often with a group of senior officials or ministers, the Cabinet decides, and a notification sets the new pay.", "kb_pm"),
   ("The government's own note says such recommendations normally take effect from the first of January twenty twenty-six.", FX(type="title", kicker="Normally", text="Effect from 1 January 2026")),
   ("But it has also told Parliament that the date of implementation will be decided by the government.", FX(type="quote", text="… shall be decided by the government.", name="Pankaj Chaudhary", role="Minister of State for Finance • Lok Sabha")),
   ("Last time, pay was due from January twenty sixteen, approved in June, and the arrears were paid within the year.", FX(type="versus", title="7th CPC: due versus approved", left=["JAN 16", "DUE FROM"], right=["JUN 16", "APPROVED"], note="arrears paid in 2016-17")),
   ("If the same pattern holds, any delay would be made good through arrears, but that is for the government to decide.", FX(type="title", kicker="If the pattern holds", text="Arrears for the gap")),
   ("Now the arithmetic, using today's lowest basic pay of eighteen thousand rupees, and these are not predictions.", FX(type="title", kicker="Simple arithmetic", text="Not a prediction")),
   ("If the multiplier were the same two point five seven as last time, the lowest basic pay would be about forty-six thousand rupees.", FX(type="timeline", title="Rs 18,000 basic pay at different multipliers", items=[["x 1.83", "Rs 32,940"], ["x 2.57", "Rs 46,260"], ["x 3.83", "Rs 68,994"]], active=1)),
   ("At the staff side's three point eight three, it would be about sixty-nine thousand; at the lowest analysts' guess of one point eight three, about thirty-three thousand.", FX(type="versus", title="The range being talked about", left=["32,940", "AT 1.83"], right=["68,994", "AT 3.83"], note="rupees a month • only the commission and the government will decide")),
   ("Whatever the number, most states usually follow with their own pay revisions, so the impact spreads far beyond Delhi, to teachers, police and state staff.", "post_deliver"),
   ("Critics, including staff leaders, doubt the eighteen-month timeline and want interim relief, while the government says the commission is working within its terms.", FX(type="title", kicker="The debate", text="Speed versus prudence")),
   ("One number, set once in ten years, will shape the salary of a postman, a soldier, a clerk and a pensioner alike.", "army"),
   ("For now, one crore seventeen lakh people wait for that number, and this channel will bring it to you the day it is announced.", ("pibda", 20)),
 ]),
]

if __name__ == "__main__":
    d = feature(13, "pay_commission", "8th Pay Commission: the number 1.17 crore families are waiting for", "VNN Special",
            "One crore seventeen lakh Indians are waiting for one number. It will reset the pay of every central government employee, soldier and pensioner for the next ten years. In this VNN Special: how India sets its own employees' pay, what the 8th Pay Commission has been asked to do, and what it could mean for your family.",
            CH, MEDIA, youtube={
                'title': "8th Pay Commission Explained: Fitment Factor, DA 63% & When New Pay Comes | VNN Special",
                'hook': "THE NUMBER 1.17 CRORE AWAIT", 'hook2': 'FITMENT • DA • PENSION',
                'first': "8th Pay Commission explained: what the Government has decided so far, what the commission (Justice Ranjana Prakash Desai) must weigh, the fitment factor debate (2.57 then, 3.83 demanded), DA at 63% from 1 July 2026, the pensioners' question and when the report is due (about May 2027).",
                'tags': ['8th Pay Commission', '8th pay commission latest news', '8th CPC', 'fitment factor', '8th pay commission fitment factor', 'DA hike 63 percent', 'dearness allowance', 'central government employees', 'pensioners news', '8th pay commission pension', 'Ranjana Prakash Desai', 'salary hike 2027', 'NC-JCM', '7th pay commission', 'DA merger'],
                'hashtags': ['#8thPayCommission', '#DAHike', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                'trend_signal': "YouTube search '8th pay commission', this week, by views (9 Dec 2026): Adda247 690K/3 d; TV9 Bharatvarsh pension update 437K/4 d; NBT fitment factor 429K/2 d; TV9 Bharatvarsh DA merge (Shiv Gopal Mishra) 419K/5 d; Sainik Welfare News old pensioners/Supreme Court 299K/3 d; Jagran Business 231K/2 d; Sainik Jeevan 174K/6 d"})
    d["feature"].update(made="9 Dec 2026", facts_as_of="9 Dec 2026 (8th CPC report not yet submitted, due ~May 2027; DA/DR 63% from 1 Jul 2026)", look="special-v3")
    json.dump(d, open(__file__.replace("src_13_pay_commission.py", "13_pay_commission.json"), "w"), ensure_ascii=False, indent=1)
