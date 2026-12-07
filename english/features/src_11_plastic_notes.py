"""VNN Special 11 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: India's plastic (polymer) currency notes – the RBI's plan to put polymer Rs 10 and Rs 20 notes in circulation at the
start of the next financial year (target April 2027), after the government approved field trials of one billion pieces
of each. Why the small notes, why now, the failed plan of 2014, what a polymer note is, the costs and the objections,
and what changes in your wallet. Facts as of 7 Dec 2026.

Trend signal (7 Dec 2026, YouTube search, this week, sorted by views): 'PLASTIC CURRENCY COMING TO INDIA FAST' (Adda247/
StudyIQ) 1.18M in 1 day; 'India Is Getting Plastic Currency Notes! RBI Governor Reveals Big Change' 678K/2 d; Kannada
'200 crore plastic notes' 240K/21 h; TV9 Bangla 219K/1 d; ABN Telugu 180K/2 d; V6 Telugu, News24 Hindi ~90K each –
the fastest-rising money story across languages after the Governor's 4 Dec remark. (Delimitation – already Special 10 –
and the Hormuz/Navy story – already Special 6 – lead the week overall.)

Official voices: RBI Governor Sanjay Malhotra (4 Dec 2026, RBI feed), the RBI's own explainer on damaged notes (26 Nov 2026),
the government's printing-and-minting company SPMCIL (official film), the RBI's torn-note message. Objections (cost per note,
plastic waste, imported raw material, machine upgrades) stated fairly in the official-record frame. Rupee sign not used on
screen (the graphics fonts have no glyph) – "Rs" instead."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
RBI_P, RBI_V = "Reserve Bank of India (X) • File photo", "Reserve Bank of India (X) • File video"
SPM_V = "Security Printing & Minting Corporation of India (X) • File video"
MEDIA = {
    # 4 Dec 2026, Mumbai: Governor Sanjay Malhotra reads the policy statement (RBI feed shared by IANS, 100 s; Governor at the desk throughout – frames checked)
    "gov": {"image": V.format("amplify_video/2128712087874744320/vid/avc1/1920x1080/ZfupYJdvppWcXpo5.mp4"), "credit": "IANS (X) • RBI file video"},
    # RBI's 4 Dec 2026 policy card: the Governor, 'Monetary Policy Statement … December 04, 2026' (photo)
    "gov_card": {"image": X.format("HYkmKONakAAtMcr"), "credit": RBI_P, "textimg": True},
    # RBI's 4 Dec 2026 highlights film (vertical; Governor's portrait at 18–21 s)
    "rbi4": {"image": V.format("amplify_video/2128821537797263360/vid/avc1/1080x1920/kF5aWQ-EY1paZZXk.mp4"), "credit": RBI_V, "textimg": True, "start": 18},
    # RBI explainer, 26 Nov 2026: how burnt / mutilated notes are assessed and exchanged (vertical, 70 s; two RBI presenters 4–70 s)
    "rbiexp": {"image": V.format("amplify_video/2125847345669763072/vid/avc1/1080x1920/Ez7nKnycUiroCpuT.mp4"), "credit": RBI_V},
    # RBI Says (RBI Kehta Hai), Jan 2025: torn notes can be exchanged at any bank branch (30 s; children with a torn note 3–27 s)
    "torn": {"image": V.format("ext_tw_video/1884173916513751040/pu/vid/avc1/1280x720/KgqtdCr063UTKWSF.mp4"), "credit": "RBI Says (X) • File video"},
    # SPMCIL official film (113 s): 12 s Finance Ministry North Block, 16 s Currency Note Press Nashik, 20 s Security Printing Press
    # Hyderabad, 24–28 s mints, 32–40 s coin making, 44 s specimen notes, 95–101 s note printing machines, 99.5 s Bank Note Paper Mill
    "spm": {"image": V.format("ext_tw_video/1535557405010194432/pu/vid/1440x648/P0d-dCTkvND6PCmC.mp4"), "credit": SPM_V},
    "spm_cnp": {"image": V.format("ext_tw_video/1535557405010194432/pu/vid/1440x648/P0d-dCTkvND6PCmC.mp4"), "credit": SPM_V, "start": 15.5, "dur": 2.5, "slow": 2},
    "spm_print": {"image": V.format("ext_tw_video/1535557405010194432/pu/vid/1440x648/P0d-dCTkvND6PCmC.mp4"), "credit": SPM_V, "start": 94.8, "dur": 4, "slow": 1.3},
    "spm_mill": {"image": V.format("ext_tw_video/1535557405010194432/pu/vid/1440x648/P0d-dCTkvND6PCmC.mp4"), "credit": SPM_V, "start": 99.3, "dur": 1.5, "slow": 3},
    "spm_sheet": {"image": V.format("ext_tw_video/1535557405010194432/pu/vid/1440x648/P0d-dCTkvND6PCmC.mp4"), "credit": SPM_V, "start": 103.2, "dur": 1.6, "slow": 3},
    "spm_spec": {"image": V.format("ext_tw_video/1535557405010194432/pu/vid/1440x648/P0d-dCTkvND6PCmC.mp4"), "credit": SPM_V, "start": 44, "dur": 3, "slow": 1.5},
    # PIB Fact Check, 9 Jun 2026: 'paper notes will be withdrawn and replaced with plastic notes from June 30' is FAKE (12.7 s)
    "pibfc": {"image": V.format("amplify_video/2064403658335543296/vid/avc1/1920x1080/PoUuW0rYTAPIrbZU.mp4"), "credit": "PIB Fact Check (X) • File video", "textimg": True},
    # RBI 'Know your currency better' – see-through register on the Rs 500 note (photo, Jul 2026)
    "know": {"image": X.format("HMmYifUaQAAiTlw"), "credit": RBI_P, "textimg": True},
    # RBI Says: MANI app reads out banknote denominations in 13 languages (photo)
    "mani": {"image": X.format("FdKZyaKaAAAuutv"), "credit": "RBI Says (X) • File photo", "textimg": True},
    # Parliament (institution library, checked 30 Nov)
    "parl_p": {"image": X.format("HYDQBqUaIAAb92F"), "credit": "Lok Sabha Secretariat (X) • File photo"},
    "ls_p": {"image": X.format("HYWYz9naoAAooTM"), "credit": "Sansad TV (X) • File photo"},
}

def FX(**k): return {"fx": k}

S_NOW = ("PTI via Outlook Money / AIR News / The Week 4 Dec 2026 (Governor Sanjay Malhotra at the post-policy press conference, 4 Dec: "
         "target unchanged – polymer notes in the next financial year, April) ; The Pioneer / ETV Bharat / Business Standard 5–6 Aug 2026 "
         "(Malhotra: 'We are targeting that they are in circulation, if everything goes as per plan, in the beginning of the next "
         "financial year') ; newsonair.gov.in 28 Jul 2026 (MoS Finance Pankaj Chaudhary, Lok Sabha written reply: government approved "
         "RBI's proposal, one billion pieces each of Rs 10 and Rs 20 polymer notes for field trials; issued alongside paper; no "
         "proposal to replace paper currency) ; PTI / Outlook Business 11 Aug 2026 (Nirmala Sitharaman, Rajya Sabha written reply: "
         "'The proposal has been approved by the government'; Section 25 of the RBI Act)")
S_FC = ("PIB Fact Check (X) 9 Jun 2026 (claim that paper notes will be withdrawn and replaced by plastic notes from 30 Jun 2026 is "
        "fake; RBI has no such plan) ; newsonair.gov.in 28 Jul 2026 (no proposal to replace paper currency)")
S_CASH = ("RBI Annual Report 2025-26 via PTI / Metro Vaartha / Devdiscourse May 2026 (banknotes in circulation up 11.9% in value, "
          "10.5% in volume; Rs 500 = 41.2% of notes and over 86% of value; Rs 10 = 16.1% of notes) ; The Week 4 Dec 2026 / NewsBytes "
          "(notes in circulation Rs 41.23 lakh crore end-March 2026 vs Rs 36.86 lakh crore) ; Drishti IAS Jul 2026 / Outlook Business "
          "2026 (cash about Rs 16–17 lakh crore a decade ago; UPI over 24,000 crore transactions a year; RBI's 'currency demand "
          "paradox')")
S_COST = ("Business Standard 29 May 2026 / Outlook Business 2026 (printing spend Rs 5,101 crore FY24, Rs 6,373 crore FY25; about "
          "23.8 billion soiled notes disposed of in FY25) ; The Week 4 Dec 2026 / NewsBytes (printing spend Rs 4,875.2 crore FY26, down "
          "23.5%; 17 billion soiled notes destroyed in FY26 vs 23.9 billion; paper mills Narmadapuram and Mysuru; presses Nashik, "
          "Dewas, Mysuru, Salboni; cotton-based paper) ; Drishti IAS / Outlook Business (about Rs 5,000 crore a year to replace "
          "currency) ; RBI (X) 26 Nov 2026 and RBI Says (X) Jan 2025 (damaged notes exchanged at banks)")
S_HIST = ("PIB / Ministry of Finance press release 28 Nov 2014 (MoS Jayant Sinha, Lok Sabha: field trial of one billion Rs 10 plastic "
          "notes in Kochi, Mysore, Jaipur, Shimla and Bhubaneswar, chosen for geographical and climatic diversity; primary objective "
          "to increase the life of notes, not to combat counterfeiting) ; Business Standard 29 May 2026 / Drishti IAS Jul 2026 (2009 "
          "proposal; 2012 approval; shelved over technological and operational challenges; 2026 – BRBNMPL invites global bids for "
          "polymer substrate) ; Outlook Business 2026 (2013–14 updates; bids due 18 Aug)")
S_POLY = ("Business Standard 29 May 2026 (thin flexible polymer film; folds like paper; resists dirt, moisture, tearing; see-through "
          "windows; Australia first, 1988, $10 note; more than 60 countries) ; The Week 4 Dec 2026 (lasts about 2.5 times longer; "
          "45 to 60 countries) ; Outlook Money 4 Dec 2026 / Outlook Business (2.5 to 4 times longer) ; Drishti IAS / Outlook Business "
          "(costs 30–60% more to make; polypropylene, India imports nearly one-fifth; ATMs and sorting machines to be recalibrated; "
          "recycling; TERI study for RBI: higher initial but lower lifecycle carbon footprint)")
S_FAKE = ("RBI Annual Report 2025-26 via Deccan Herald / Daily Pioneer / PSU Watch May 2026 (counterfeits detected 2,29,746 in FY26 vs "
          "2,17,396, up 5.7%; Rs 500: 1,41,907 vs 1,17,722, up about 20%; Rs 20: 373 vs 253) ; RBI (X) Jul 2026 (see-through register) ; "
          "RBI Says (X) (MANI app reads denominations in 13 languages)")

CH = [
 ch("RBI & YOUR MONEY", "Mumbai, Maharashtra", "Two hundred crore notes", "Act one. Two hundred crore notes.",
    "200 CR", "polymer notes for the trial", ["Rs 10 and Rs 20 first", "Target: next April", "Paper notes stay"], S_NOW + " ; " + S_FC, [
   ("Fourth of December, Mumbai, and the Reserve Bank's Governor is taking questions after the interest-rate decision.", ("gov", 70)),
   ("One question is not about loans at all, but about the notes in your pocket.", "gov_card"),
   ("Governor Sanjay Malhotra says the plan has not changed: plastic notes in the next financial year.", FX(type="title", kicker="RBI's target", text="Plastic notes from April")),
   ("He had first set that target in August, and his words were careful.", ("gov", 40)),
   ("We are targeting that they are in circulation, if everything goes as per plan, in the beginning of the next financial year.", FX(type="quote", text="We are targeting that they are in circulation, if everything goes as per plan, in the beginning of the next financial year.", name="Sanjay Malhotra", role="Governor, Reserve Bank of India • August 2026")),
   ("The government has already approved the trial, and told Parliament so in writing.", "parl_p"),
   ("One hundred crore ten-rupee notes and one hundred crore twenty-rupee notes, made of polymer, a kind of plastic.", FX(type="versus", title="The field trial", left=["100 CR", "Rs 10 NOTES"], right=["100 CR", "Rs 20 NOTES"], note="one billion pieces of each • approved by the government in 2026")),
   ("That is two hundred crore new notes, more than one for every person in India.", FX(type="number", value=200, suffix=" CRORE", label="polymer notes in the trial", sub="about 145 crore people in India", kicker="Step one")),
   ("Ten and twenty are no accident: they are the notes that wear out fastest.", "spm_sheet"),
   ("Within a day, the story was everywhere, in Hindi, Kannada, Telugu and Bangla.", ("rbi4", 18)),
   ("And so were the rumours that your paper money would soon be worthless.", "pibfc"),
   ("It will not be: the government says plastic notes will run alongside paper notes, and there is no proposal to replace paper.", FX(type="versus", title="What the government told Parliament", left=["PAPER", "STAYS LEGAL"], right=["PLASTIC", "ALONGSIDE"], note="no proposal to replace paper currency")),
   ("So why change the rupee at all, in a country that now pays with its phones?", ("gov", 10)),
   ("Here is the Governor on the morning of the fourth of December, announcing the decisions of the Reserve Bank.", ("gov", 0)),
 ]),
 film("Mumbai, Maharashtra", "The Governor, in his own words", "RBI Governor Sanjay Malhotra announces the Reserve Bank's decisions.", "gov", 0, 95,
      "This official video shows RBI Governor Sanjay Malhotra announcing the Reserve Bank's decisions.", S_NOW, tag="IN THEIR OWN WORDS",
      speaker={"name": "Sanjay Malhotra", "role": "Governor, Reserve Bank of India • 4 December 2026"}),
 ch("RBI & YOUR MONEY", "New Delhi", "The cash paradox", "Act two. The cash paradox.",
    "41 LAKH CR", "rupees of notes in circulation", ["Cash keeps growing", "Rs 500: 86% of value", "1 in 6 notes is Rs 10"], S_CASH, [
   ("Picture a tea stall anywhere in India, with a QR code taped to the counter.", FX(type="title", kicker="Picture this", text="A QR code at every tea stall")),
   ("India now makes more than twenty-four thousand crore UPI payments in a single year.", FX(type="number", value=24000, suffix=" CR", label="UPI payments a year", sub="the world's biggest real-time payment system", kicker="Digital India")),
   ("With so many people paying by phone, you would expect cash to be slowly disappearing from Indian wallets.", ("gov", 20)),
   ("It is not, and the Reserve Bank's own numbers prove it.", FX(type="title", kicker="The paradox", text="Cash keeps growing")),
   ("A decade ago, about seventeen lakh crore rupees of notes were in circulation.", FX(type="versus", title="Notes in circulation", left=["17", "A DECADE AGO"], right=["41", "MARCH 2026"], note="lakh crore rupees of banknotes in circulation")),
   ("By March this year, it had reached forty-one lakh crore rupees, up almost twelve percent in a single year.", FX(type="number", value=41.23, dec=2, suffix=" LAKH CR", label="rupees of notes in circulation", sub="end of March 2026 • up 11.9% in a year")),
   ("The Reserve Bank has a name for this: the currency demand paradox.", "gov_card"),
   ("The five-hundred-rupee note carries most of that money, about eighty-six percent of its value.", FX(type="versus", title="The Rs 500 note", left=["41%", "OF ALL NOTES"], right=["86%", "OF ALL VALUE"], note="RBI Annual Report 2025-26")),
   ("But count the notes instead of the money, and the small notes appear everywhere.", "spm_spec"),
   ("About one in every six notes in India is a ten-rupee note.", FX(type="ring", value=16, suffix="%", label="of all notes are Rs 10 notes", sub="16.1% of banknotes by number, March 2026", kicker="The everyday note")),
   ("Tens and twenties buy the tea, the bus ticket and the vegetables, and they change hands many times a day.", "mani"),
   ("That is why they wear out first, folded, wet, torn and taped.", ("rbiexp", 30)),
   ("Every one of them was printed in a handful of high-security places, run by the government and the Reserve Bank.", "spm_cnp"),
   ("This is the government's own film of where India's money is made.", ("spm", 12)),
 ]),
 film("Nashik, Maharashtra", "Where India's money is made", "The government's printing and minting company's own film of its presses and mints.", "spm", 12, 60,
      "This official video shows the presses and mints of the Security Printing and Minting Corporation of India.", S_COST, tag="OFFICIAL FILM",
      speaker={"name": "SPMCIL", "role": "Security Printing & Minting Corporation of India • official film"}),
 ch("RBI & YOUR MONEY", "Nashik, Maharashtra", "Seventeen hundred crore notes a year", "Act three. Seventeen hundred crore notes a year.",
    "17 BILLION", "soiled notes destroyed in a year", ["Rs 4,875 crore printing bill", "Paper wears out fast", "Damaged notes exchanged"], S_COST, [
   ("India's notes are printed at four presses: Nashik, Dewas, Mysuru and Salboni.", FX(type="timeline", title="Where your notes are printed", items=[["Nashik", "Currency Note Press"], ["Dewas", "Bank Note Press"], ["Mysuru", "RBI's note press"], ["Salboni", "RBI's note press"]], active=4)),
   ("The paper is not really paper: it is made mostly from cotton, at mills in Narmadapuram and Mysuru.", "spm_mill"),
   ("Huge sheets of notes come off the presses, are checked, numbered, cut and packed.", "spm_print"),
   ("Then they travel in secure trucks to currency chests, then to bank branches, and finally to you.", "spm_sheet"),
   ("And then the wear begins, in sweaty pockets, wet monsoon wallets and crowded bus queues.", ("rbiexp", 10)),
   ("In twenty twenty-four to twenty-five, the Reserve Bank disposed of about two thousand three hundred and eighty crore soiled notes.", FX(type="number", value=23.8, dec=1, suffix=" BILLION", label="soiled notes disposed of", sub="2024-25 • about 2,380 crore notes", kicker="One year")),
   ("Last year, it was still about seventeen hundred crore notes.", FX(type="versus", title="Soiled notes destroyed", left=["23.8", "2024-25"], right=["17", "2025-26"], note="billion soiled notes • RBI Annual Reports")),
   ("Most of the notes pulled out and shredded are the low-value notes people use every day.", ("rbiexp", 15)),
   ("Every one of those notes has to be printed again.", "spm_print"),
   ("The bill for printing notes rose from about five thousand one hundred crore rupees to over six thousand three hundred crore in one year.", FX(type="versus", title="RBI's note-printing bill", left=["5,101", "2023-24"], right=["6,373", "2024-25"], note="crore rupees • RBI Annual Reports")),
   ("Last year it came down to four thousand eight hundred and seventy-five crore rupees, but replacing worn-out currency still costs about five thousand crore rupees a year.", FX(type="number", value=4875, suffix=" CR", label="rupees spent printing notes", sub="2025-26 • down 23.5% from the year before")),
   ("For you, a damaged note is a small daily headache.", ("torn", 5)),
   ("The shopkeeper refuses it, and you are not sure the bank will take it.", ("rbiexp", 20)),
   ("The Reserve Bank has rules for exactly that, and it explains them in its own words.", ("rbiexp", 4)),
 ]),
 film("Mumbai, Maharashtra", "What happens to a damaged note", "The Reserve Bank explains how burnt and damaged notes are assessed and exchanged.", "rbiexp", 3, 67,
      "This official video shows the Reserve Bank explaining how damaged notes are exchanged.", S_COST, tag="IN THEIR OWN WORDS",
      speaker={"name": "Reserve Bank of India", "role": "Explainer on damaged and burnt notes • November 2026"}),
 ch("RBI & YOUR MONEY", "Kochi, Kerala", "The plan that waited twelve years", "Act four. The plan that waited twelve years.",
    "5 CITIES", "chosen for the first trial", ["Proposed in 2009", "Trial cities in 2014", "Shelved, then revived"], S_HIST + " ; " + S_NOW, [
   ("This is not the first time India has tried plastic money.", "spm_spec"),
   ("In two thousand and nine, the Reserve Bank proposed one hundred crore plastic ten-rupee notes.", FX(type="timeline", title="India's long road to plastic notes", items=[["2009", "RBI proposes plastic Rs 10"], ["2014", "Five trial cities named"], ["2016", "Plan stays on the shelf"], ["2026", "Bids, then approval"], ["Apr 2027", "Target: in circulation"]], active=1)),
   ("In twenty fourteen, the government told the Lok Sabha where the trial would run.", "ls_p"),
   ("Five cities: Kochi, Mysuru, Jaipur, Shimla and Bhubaneswar.", FX(type="timeline", title="The 2014 trial cities", items=[["Kochi", "coastal and humid"], ["Mysuru", "southern plateau"], ["Jaipur", "hot and dry"], ["Shimla", "cold hills"], ["Bhubaneswar", "eastern coast"]], active=5)),
   ("They were picked for their different climates, from humid coast to cold hills to desert heat.", FX(type="title", kicker="Why these five", text="Five climates, one test")),
   ("The government said the main aim was to make notes last longer, not to fight counterfeiting.", FX(type="quote", text="The primary objective … is to increase its life and not to combat counterfeiting.", name="Ministry of Finance", role="Reply in the Lok Sabha • November 2014")),
   ("For years after that, the Finance Ministry kept telling Parliament that the idea was still under consideration.", "ls_p"),
   ("But the trial never reached your wallet.", "spm_spec"),
   ("The technology was new, and the machines that count, sort and dispense cash were not ready for it.", "spm_print"),
   ("Then came demonetisation in twenty sixteen, and the plan stayed on the shelf.", FX(type="title", kicker="2016", text="Back on the shelf")),
   ("This year, it came back.", FX(type="title", kicker="2026", text="The plan returns")),
   ("The Reserve Bank's own printing company invited global bids for polymer sheets, and the government approved the trial in the summer.", ("gov", 50)),
   ("Finance Minister Nirmala Sitharaman told the Rajya Sabha in a written reply that the proposal had been approved.", FX(type="quote", text="The proposal has been approved by the government.", name="Nirmala Sitharaman", role="Union Finance Minister • written reply, Rajya Sabha, August 2026")),
   ("So what exactly is a plastic note, and why do dozens of countries already use one?", "know"),
 ]),
 ch("RBI & YOUR MONEY", "New Delhi", "Plastic that folds like paper", "Act five. Plastic that folds like paper.",
    "2.5–4x", "longer life than paper notes", ["Resists water and dirt", "Costs 30–60% more", "Concerns: waste, imports"], S_POLY, [
   ("Hold a polymer note and it feels smooth, thin and slightly slippery.", "know"),
   ("It is not stiff like a card: it folds and crumples like paper, then springs back.", FX(type="title", kicker="Polymer", text="Folds like paper")),
   ("It is made from a thin film of plastic, so water, sweat and dirt do not soak in.", FX(type="title", kicker="Made of", text="A thin plastic film")),
   ("Polymer notes can carry clear see-through windows and other features that are hard to copy.", "know"),
   ("Most importantly, they last much longer: about two and a half to four times as long as paper.", FX(type="versus", title="How long a note lasts", left=["1x", "PAPER NOTE"], right=["2.5–4x", "POLYMER NOTE"], note="international estimates cited for the RBI's plan")),
   ("Australia issued the world's first polymer note in nineteen eighty-eight.", FX(type="timeline", title="Polymer money around the world", items=[["1988", "Australia: first polymer note"], ["Next", "New Zealand, Romania"], ["Also", "Canada, UK, Singapore, Vietnam"], ["Today", "45–60+ countries"]], active=4)),
   ("Today, somewhere between forty-five and sixty countries use polymer for some or all of their notes.", FX(type="number", value=60, **{"from": 0}, suffix="+", label="countries with polymer notes", sub="some or all denominations • estimates range from 45", kicker="Worldwide")),
   ("There is a catch, and it is fair to state it.", ("gov", 30)),
   ("A polymer note costs about thirty to sixty percent more to make than a paper one.", FX(type="ring", value=60, suffix="%", label="higher cost to make, at most", sub="estimates: 30% to 60% more per note than paper", kicker="The catch")),
   ("Critics also point to plastic waste, and to polypropylene, the raw material, of which India imports nearly a fifth of its needs.", FX(type="ring", value=20, suffix="%", label="of India's polypropylene is imported", sub="nearly one-fifth • prices follow crude oil")),
   ("ATMs, counting machines and sorting machines will have to be adjusted too.", FX(type="title", kicker="Before launch", text="Machines must adapt")),
   ("The answer the planners give is the lifetime cost: fewer notes printed, fewer trucks, fewer notes burned.", "spm_sheet"),
   ("A study for the Reserve Bank by the research institute TERI found a higher carbon footprint at the start, but a lower one over the note's whole life.", FX(type="versus", title="Carbon footprint, TERI study for the RBI", left=["HIGHER", "AT PRINTING"], right=["LOWER", "OVER ITS LIFE"])),
   ("And there is one more thing paper cannot do as well: stop the fakes.", "spm_spec"),
 ]),
 ch("RBI & YOUR MONEY", "Mumbai, Maharashtra", "The fake note problem", "Act six. The fake note problem.",
    "2.3 LAKH", "fake notes caught in a year", ["Fakes up 5.7%", "Rs 500 fakes up 20%", "Know your note"], S_FAKE + " ; " + S_POLY, [
   ("Every year, banks and the Reserve Bank catch lakhs of fake notes.", "know"),
   ("Last year, they found two lakh twenty-nine thousand seven hundred and forty-six of them.", FX(type="number", value=229746, label="fake notes detected", sub="2025-26 • up 5.7% from 2,17,396", kicker="Counterfeits")),
   ("Most were five-hundred-rupee notes, and those fakes rose by about twenty percent in a year.", FX(type="versus", title="Fake Rs 500 notes detected", left=["1.18 L", "2024-25"], right=["1.42 L", "2025-26"], note="lakh fake notes • 1,17,722 → 1,41,907 • up about 20%")),
   ("Even the humble twenty-rupee note is copied: three hundred and seventy-three fakes last year, against two hundred and fifty-three the year before.", FX(type="versus", title="Fake Rs 20 notes detected", left=["253", "2024-25"], right=["373", "2025-26"], note="RBI Annual Report 2025-26")),
   ("Polymer notes are harder to copy, because a see-through window cannot be printed on an ordinary printer.", "know"),
   ("But the Reserve Bank is not promising a fake-free future.", ("gov", 60)),
   ("The trial is about life, cost and how the notes behave in Indian heat, rain and pockets.", FX(type="title", kicker="The real test", text="Heat, rain and pockets")),
   ("Until the new notes arrive, the best protection against a fake is still your own eyes.", "know"),
   ("Hold a five-hundred-rupee note against the light, and the number five hundred appears in the see-through register.", "know"),
   ("For people who cannot see well, the Reserve Bank's MANI app reads out a note's value in thirteen languages.", "mani"),
   ("And if a note is torn or soiled, you do not have to lose it.", ("torn", 13)),
   ("Any bank branch can exchange it, as the Reserve Bank keeps reminding families.", ("torn", 19)),
   ("A new material alone will not end fakes, which is why every polymer note will still carry the Reserve Bank's security features.", ("gov", 80)),
   ("Here is how it tells that story.", ("torn", 0)),
 ]),
 film("Mumbai, Maharashtra", "The Reserve Bank's message on torn notes", "The Reserve Bank's message: torn notes can be exchanged at any bank.", "torn", 0, 29,
      "This official video shows the Reserve Bank's message that torn notes can be exchanged at any bank branch.", S_COST, tag="OFFICIAL FILM",
      speaker={"name": "RBI Kehta Hai", "role": "Reserve Bank of India public awareness film"}),
 ch("RBI & YOUR MONEY", "New Delhi", "What changes in your wallet", "Act seven. What changes in your wallet.",
    "APRIL 2027", "target for the first polymer notes", ["Paper stays legal", "Trial first, then more", "Ignore fake forwards"], S_NOW + " ; " + S_FC, [
   ("So, what changes for you, and when?", "gov_card"),
   ("If everything goes to plan, the first polymer ten and twenty-rupee notes reach circulation at the start of the next financial year.", FX(type="timeline", title="The road to your wallet", items=[["Jul–Aug 2026", "Government approves trial"], ["4 Dec 2026", "Governor: target unchanged"], ["Apr 2027", "First polymer notes"], ["Then", "Trial results"], ["Later", "Regular issue decision"]], active=3)),
   ("First comes the trial, two hundred crore notes, and only if it works will they become a regular issue.", FX(type="number", value=200, suffix=" CRORE", label="notes in the trial", sub="100 crore Rs 10 + 100 crore Rs 20")),
   ("Your paper notes stay legal tender, whether they are ten rupees or five hundred.", FX(type="title", kicker="Most important", text="Paper notes stay legal")),
   ("Nobody will ask you to exchange them, and there is no deadline.", "pibfc"),
   ("When a message says your paper money expires on a certain date, check it: the government's fact-checkers have already called one such claim fake.", ("pibfc", 4)),
   ("If you are a shopkeeper, expect a new feel in the cash drawer, but the same value.", "mani"),
   ("If you use ATMs, banks and machine makers will have to recalibrate them for the new notes.", FX(type="title", kicker="ATMs", text="Recalibrated for polymer")),
   ("And if the trial succeeds, India could print fewer notes, spend less replacing them, and burn fewer worn-out notes every year.", FX(type="versus", title="If the trial works", left=["MORE", "NOTES LAST"], right=["FEWER", "NOTES REPRINTED"], note="the RBI's case for polymer: life, cost and security")),
   ("For the small trader with a damp cash drawer, or the bus conductor counting change all day, a note that does not tear is a real relief.", FX(type="title", kicker="For millions", text="A note that does not tear")),
   ("Seventeen hundred crore notes were destroyed last year.", FX(type="number", value=17, suffix=" BILLION", label="soiled notes destroyed in a year", sub="2025-26")),
   ("A note that lasts three times as long changes that number.", "spm_sheet"),
   ("Next April, the ten-rupee note you hand over for a cup of tea may be the first plastic rupee in your life.", "spm_spec"),
   ("The Governor's target has not moved, and the countdown has begun.", ("gov", 90)),
 ]),
]

if __name__ == "__main__":
    d = feature(11, "plastic_notes", "Paper to plastic: the new notes in your wallet", "VNN Special",
            "Every year, India destroys about seventeen hundred crore notes that are too dirty or torn to use. Now the Reserve Bank wants your ten and twenty-rupee notes to be made of plastic. In this VNN Special: why your small notes wear out first, the plan that waited twelve years, and what plastic money changes for you.",
            CH, MEDIA, youtube={
                'title': "Plastic Notes in India Explained: RBI's Polymer ₹10, ₹20 Notes from April 2027 – What Changes for You | VNN Special",
                'hook': "YOUR TENNER GOES PLASTIC", 'hook2': '200 CRORE NOTES',
                'first': "Plastic currency notes in India explained: RBI Governor Sanjay Malhotra says polymer ₹10 and ₹20 notes are targeted for the start of the next financial year (April 2027), after the government approved field trials of 100 crore notes of each. Paper notes stay legal tender.",
                'tags': ['plastic notes India', 'plastic currency notes', 'polymer notes RBI', 'polymer currency India', 'RBI plastic notes April 2027', '₹10 ₹20 plastic notes', 'RBI Governor Sanjay Malhotra', 'new currency notes 2027', 'plastic money India', 'RBI new notes', 'polymer banknotes', 'is paper currency banned', 'fake notes RBI annual report', 'currency in circulation India', 'RBI news today'],
                'hashtags': ['#PlasticNotes', '#RBI', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'RBI & your money',
                'trend_signal': "YouTube search, this week, by views (7 Dec 2026): 'PLASTIC CURRENCY COMING TO INDIA FAST' (Adda247/StudyIQ) 1.18M/1 d; 'India Is Getting Plastic Currency Notes! RBI Governor Reveals Big Change' 678K/2 d; Kannada '200 crore plastic notes' 240K/21 h; TV9 Bangla 219K/1 d; ABN Telugu 180K/2 d"})
    d["feature"].update(made="7 Dec 2026", facts_as_of="7 Dec 2026 (Governor's 4 Dec 2026 remark; trial approved Jul–Aug 2026; target start of FY 2027-28)", look="special-v3")
    json.dump(d, open(__file__.replace("src_11_plastic_notes.py", "11_plastic_notes.json"), "w"), ensure_ascii=False, indent=1)
