"""VNN Special 8 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: "Under attack: is your money safe in India's banks?" – the December 2026 wave of cyber incidents at Indian banks,
told from the official record: the Rs 92.54 crore Bank of Maharashtra heist (14-17 Dec 2026, MahaPay corporate platform,
maker-checker and OTP defeated, 1,113 transfers into accounts at 57 banks; Rs 86 crore+ from the Maharashtra rural roads
scheme account, about Rs 3.5-3.9 crore from the BCCI; bank restored the money to the affected accounts; Pune police froze about
Rs 15 crore, then ~Rs 20-21 crore; first two arrests 27 Dec), the other disclosures (Bank of India suspended online transfers
24 Dec; CSB Bank unauthorised transactions; Punjab & Sind Bank attempt 22 Dec, no loss; Indian Bank internet banking down for
days, restored 23 Dec as "precautionary security maintenance"; Kotak cloud activity 14 Dec; SBI 3,897 records on the dark web
in Oct), the AI threat (FM + MeitY minister meeting with banks 23 Apr 2026; FM in Pune 24 Apr: "may not be sufficient …
something far more versatile"; CERT-In: 9.18 lakh incidents against banks Jan 2025-Jun 2026; I4C/CERT-In advisory 5 Nov 2026:
AI agents, report within six hours to CERT-In and RBI), RBI's 14 Dec meeting with bank executive directors (specialist teams),
the mule-account machinery (I4C Suspect Registry: 32.08 lakh Layer-1 mule accounts shared, Rs 25,698 crore of transactions
declined; I4C-RBIH MoU 12 May 2026; I4C crackdown 10 Dec 2026: 38 locations, 8 states, 49 arrests), the bigger theft from
ordinary people (NCRP FY24-FY26: 53.87 lakh complaints, Rs 56,087 crore reported, Rs 9,079 crore under lien, Rs 206 crore
refunded; CFCFRMS: Rs 11,158 crore saved, 32.80 lakh complaints, to 30 Jun 2026), the PM's "Stop, think, take action" and
RBI's new customer-liability rules for transactions from 1 Jan 2027 (bank at fault: zero; third-party breach: zero if reported
within five days; 85% / up to Rs 25,000 once-in-a-lifetime compensation for losses up to Rs 50,000; 45 days to resolve).
Objections stated fairly: CPI(M) Rajya Sabha MP A A Rahim sought an independent probe into the SBI leak; the Internet Freedom
Foundation asked why customers were not told.

Slot 8 replaces Special 8 'Seven point nine' (GDP, made 5 Dec 2026, off air since ~13 Dec, held for stock shots and retired by
the 14 Dec fresh-news decision, never uploaded to YouTube in English – master in git history; the Kannada version is untouched).
Slots 2, 3, 4 are off air but NOT on YouTube yet, so they are not overwritten.

Trend signal (28 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): bank cyber attacks ≈ 13M – Ravish Kumar
Official 'बैंकों पर बढ़ रहे हैं साइबर हमले' 3.25M/3 d; Pushkar Raj Thakur 'Indian Banks पर लगातार हो रहे Cyber Attacks' 1.89M/1 d;
CryptoWala 'Bank of India Under Attack: 6 Indian Banks Hit in 1 Month' 1.52M/3 d; The Deshbhakt 'AI-powered Cyberattacks Being
Used To Rob Banks?' 1.35M/1 d; NDTV India 'साइबर ठगों ने बिना OTP के…' 1.22M/5 d; DD News Decode 1.02M + 0.72M (outlet – not used);
Pudhari 'Bank of Maharashtra Cyber Attack' 0.95M/6 d; plus the bank cash crunch ≈ 6M (Nayi Parakh 1.18M/2 d, StudyIQ 755K/4 d).
Bigger but not chosen: Jaishankar 'Fragile Five' 19.8M (Special 7), PM 'Trump carpet' rally (party attack), Netflix trailers,
protein powder liver damage (overlaps Special 5), Sheikh Hasina's return (Bangladesh politics).

Voices / films (owners' own X uploads, downloaded with common/xpost.py, contact sheets looked at, speech by faster-whisper;
trimmed, re-encoded and re-hosted unchanged in english/features/films/bc_*.mp4):
 - Narendra Modi (X) 1850506408971669920 – Mann Ki Baat film on 'digital arrest' (Hindi, burnt-in English subtitles):
   film 278.5-340.5 s (first 2.5 s = a newspaper clipping, cut) ("don't share personal information … second step, think … third step, take action: 1930,
   cybercrime.gov.in, tell family and police"); b-roll 110-190 s, 207.5-227.5 s and 396-420 s (newspaper-clipping frames ~198-207 s left out) (agencies blocked lakhs of SIMs and accounts).
 - CyberDost I4C (X) 2006674910987604213 – Rajneesh Gupta, Joint Commissioner of Police, IFSO, Delhi Police: 0-56 s (Hindi;
   what to do in the first minutes after a fraud: call 1930, note the account number, date and time; the sooner, the more
   money is stopped).
 - Ministry of Information and Broadcasting (X) 2129191559510048994 – 'Digital Arrest' explainer: 16-88 s (Hindi).
 - Nirmala Sitharaman Office (X) 2047586170507554966 – FM at SBI's Pune office, 24 Apr 2026 (b-roll; her AI line at 54-69 s).
 - State Bank of India (X) 2061421832197321124 – 'jumped deposit' scam animation (b-roll 30-75 s).
 - CyberDost I4C (X) loan-app video (SP Dhanbad, b-roll 30-75 s).
No owner speaking clip of the RBI Governor on fraud (RBI's X has only a live broadcast and outlet-credited interviews; YouTube
blocked from the cloud) → RBI's own photos + his words as published. No video from Bank of Maharashtra or Pune police on X.
Photos: Ministry of Finance (X) 23 Apr 2026 meeting; Nirmala Sitharaman Office (X) SBI Pune; Amit Shah (X) and PIB India (X)
1930 review; Amit Shah (X) consultative committee; PMO India (X) digital-arrest cards; CBI (X) alert card; RBI (X); PIB
Parliament card. No outlet clips, no stock, no AI frames (the CyberDost AEPS video was skipped: it has AI-generated stills)."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
RBI = "Reserve Bank of India (X) • File photo"
MEDIA = {
    # --- films and b-roll (owners' own X videos, trimmed, re-hosted unchanged) ---
    "f_pm": {"image": FILMS.format("bc_pm.mp4"), "credit": "Narendra Modi (X) • File video • Mann Ki Baat"},
    "v_pmgfx": {"image": FILMS.format("bc_pmgfx.mp4"), "credit": "Narendra Modi (X) • File video • Mann Ki Baat"},
    "v_pmgfx2": {"image": FILMS.format("bc_pmgfx2.mp4"), "credit": "Narendra Modi (X) • File video • Mann Ki Baat"},
    "v_pmblock": {"image": FILMS.format("bc_pmblock.mp4"), "credit": "Narendra Modi (X) • File video • Mann Ki Baat"},
    "f_jcp": {"image": FILMS.format("bc_jcp.mp4"), "credit": "CyberDost I4C (X) • File video"},
    "f_mib": {"image": FILMS.format("bc_mib.mp4"), "credit": "Ministry of Information and Broadcasting (X) • File video"},
    "v_fm": {"image": FILMS.format("bc_fm.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • Pune"},
    "v_sbi": {"image": FILMS.format("bc_sbi.mp4"), "credit": "State Bank of India (X) • File video"},
    "v_sp": {"image": FILMS.format("bc_sp.mp4"), "credit": "CyberDost I4C (X) • File video"},
    # --- the Finance Ministry and banks ---
    "fm_meet": {"image": X.format("HGmgKmfbYAAXnil"), "credit": "Ministry of Finance (X) • File photo • 23 April 2026"},
    "fm_meet2": {"image": X.format("HGmgKmkbgAAMMmp"), "credit": "Ministry of Finance (X) • File photo • Meeting with banks"},
    "fm_meet3": {"image": X.format("HGmgKmpbwAAfryf"), "credit": "Ministry of Finance (X) • File photo • Meeting with banks"},
    "fm_sbi": {"image": X.format("HGp_irFbIAA35on"), "credit": "Nirmala Sitharaman Office (X) • File photo • SBI, Pune"},
    "fm_sbi2": {"image": X.format("HGp_f8xbkAAxMyO"), "credit": "Nirmala Sitharaman Office (X) • File photo • SBI, Pune"},
    "fm_sbi3": {"image": X.format("HGp_l35bUAArxkZ"), "credit": "Nirmala Sitharaman Office (X) • File photo • SBI, Pune"},
    "fm_sebi": {"image": X.format("HGv1dZRaQAE_Fec"), "credit": "PIB India (X) • File photo • SEBI Foundation Day"},
    # --- Home Ministry, I4C ---
    "hm_1930": {"image": X.format("HLBikiJaAAA5w8t"), "credit": "Amit Shah (X) • File photo • 1930 helpline review"},
    "hm_1930b": {"image": X.format("HLBikiJboAA9Y6m"), "credit": "Amit Shah (X) • File photo • 1930 helpline review"},
    "pib_1930": {"image": X.format("HLEgWSLbAAA58Q8"), "credit": "PIB India (X) • File photo • 1930 helpline review"},
    "hm_cc": {"image": X.format("GjfwlCAasAAf9X_"), "credit": "Amit Shah (X) • File photo • Consultative Committee on cyber security"},
    "hm_cc2": {"image": X.format("GjfwqAJbYAAZZKu"), "credit": "Amit Shah (X) • File photo • Consultative Committee on cyber security"},
    "pib_parl": {"image": X.format("HaOf9zObsAE6LzX"), "credit": "PIB India (X) • File photo", "textimg": True},
    "cbi_card": {"image": X.format("HMn6nl1aYAAoEB3"), "credit": "CBI (X) • File photo", "textimg": True},
    # --- PMO digital arrest cards ---
    "pmo_1": {"image": X.format("Ga38_LPWgAAuejI"), "credit": "PMO India (X) • File photo • Mann Ki Baat", "textimg": True},
    "pmo_2": {"image": X.format("Ga39ABJWgAI6oU3"), "credit": "PMO India (X) • File photo • Mann Ki Baat", "textimg": True},
    "pmo_3": {"image": X.format("Ga39BdsXsAApXcO"), "credit": "PMO India (X) • File photo • Mann Ki Baat", "textimg": True},
    # --- RBI ---
    "rbi_gov": {"image": X.format("HZ5iGC-bwAAAZ18"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_sg": {"image": X.format("HZQJIE8bsAEffiE"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_meet": {"image": X.format("HZvsCGNaQAAM1K4"), "credit": RBI + " • Meeting with bankers"},
    "rbi_card": {"image": X.format("HaRz5P2boAA6CBl"), "credit": RBI, "textimg": True},
}

def FX(**k): return {"fx": k}

S_HEIST = ("AIR News 22 Dec 2026 (Pune Police Commissioner Amitesh Kumar: six detained; about Rs 15 crore frozen; bank restored the full "
           "Rs 92.54 crore to the affected accounts; Gram Sadak Yojana and BCCI accounts; nodal officers of 57 banks) ; The Pioneer 23 Dec "
           "2026 (Rs 92.52 crore, 14-17 Dec, 1,113 transactions to accounts across 57 banks; OTP and maker-checker weaknesses) ; Outlook "
           "India 27 Dec 2026 (couple arrested; MahaPay corporate payment platform; about Rs 21 crore frozen; 65,000 accounts traced) ; India "
           "TV 27 Dec 2026 (Pune couple arrested) ; common/research/2026-12-20-bank-of-maharashtra-cyber-fraud.md (exchange filing 19 Dec; "
           "Rs 88 crore road-scheme account, Rs 3.5 crore BCCI) ; BeInCrypto 25 Dec 2026 (stock fell more than 6% on 21 Dec; BCCI reported "
           "no loss) ; https://newsonair.gov.in/pune-police-detains-6-persons-in-connection-with-cyberattack-on-bank-of-maharashtra/ ; "
           "https://dailypioneer.com/business/bank-of-maharashtra-cyber-fraud-rbi-steps-up-alert-asks-banks-to-fix-software-vulnerabilities ; "
           "https://www.outlookindia.com/national/pune-couple-arrested-in-rs-9254-crore-bank-of-maharashtra-cyber-fraud ; "
           "https://www.indiatvnews.com/maharashtra/pune-couple-arrested-in-rs-92-crore-bank-of-maharashtra-cyber-fraud-case-2026-12-27-1062965 ; "
           "https://beincrypto.com/indian-banks-cyberattacks-rbi-fraud-rules/")
S_WEEK = ("Outlook Money 27 Dec 2026 (eight lenders: Bank of India, Bank of Maharashtra, Bank of Baroda claim unverified, Indian Bank, "
          "Kotak 14 Dec, CSB Bank, Punjab & Sind Bank 22 Dec, SBI 3,897 records; no evidence of one coordinated attack) ; News24 25 Dec 2026 "
          "(Bank of India filing 24 Dec: attempted incident, fund transfers, beneficiary additions and QR payments suspended, no material "
          "impact) ; Free Press Journal 23 Dec 2026 (Indian Bank restored internet banking; 'precautionary security maintenance'; IndSMART "
          "app kept working) ; India TV 25 Dec 2026 (Punjab & Sind Bank 22 Dec; CSB Bank; SBI Life) ; Business Standard 21 Oct 2026 (SBI: "
          "3,897 customer records on the dark web) ; https://www.outlookmoney.com/banking/cyberattacks-hit-sbi-bank-of-india-and-six-other-banks-is-your-bank-among-them ; "
          "https://news24online.com/india/bank-of-india-suspends-online-fund-transfers-qr-payments-after-suspected-cyberattack-which-services-are-affected/966029/ ; "
          "https://freepressjournal.in/business/indian-bank-restores-internet-banking-after-days-of-disruption-know-what-forced-the-lender-to-suspend-services ; "
          "https://www.indiatvnews.com/business/news/cyberattacks-rock-banks-in-december-money-up-to-rs-200-crore-at-risk-know-how-to-protect-your-account-2026-12-25-1062851 ; "
          "https://business-standard.com/industry/banking/sbi-customer-data-dark-web-cybersecurity-pii-cert-in-126102100304_1.html")
S_AI = ("Ministry of Finance (X) 23 Apr 2026 (FM and MeitY minister chair meeting with banks, CERT-In, RBI, NPCI on AI models weaponising "
        "software vulnerabilities) ; Zee Business / Business Today 24 Apr 2026 (FM in Pune: 'may not be sufficient … something far more "
        "versatile') ; Free Press Journal 17 Dec 2026 (RBI 14 Dec meeting with executive directors: specialist teams; CERT-In 9.18 lakh "
        "incidents against banks Jan 2025-Jun 2026: 5.70 lakh in 2025, 3.48 lakh in H1 2026, government data in Parliament) ; AIR News 5 "
        "Nov 2026 (I4C advisory: AI agents; report to CERT-In within six hours; banks also to RBI's DAKSH portal) ; The Pioneer 23 Dec 2026 "
        "(RBI asked banks to plug software vulnerabilities; Finance Ministry working with RBI and IBA) ; "
        "https://x.com/FinMinIndia/status/2047345379667235043 ; "
        "https://www.zeebiz.com/personal-finance/banking/news-banks-need-something-new-far-more-versatile-nirmala-sitharaman-on-ai-cyber-threats-394253 ; "
        "https://www.businesstoday.in/technology/story/we-need-something-far-more-versatile-nirmala-sitharaman-flags-anthropic-mythos-ai-as-new-risk-to-banks-527335-2026-04-24 ; "
        "https://www.freepressjournal.in/business/rbi-directs-banks-to-strengthen-cybersecurity-hire-specialised-teams-amid-rising-cyberattacks-report ; "
        "https://newsonair.gov.in/i4c-cautions-banks-and-fintech-firms-against-ai-driven-cyberattacks/ ; "
        "https://dailypioneer.com/business/bank-of-maharashtra-cyber-fraud-rbi-steps-up-alert-asks-banks-to-fix-software-vulnerabilities")
S_MULE = ("PIB 22 Jul 2026 'National Cybercrime Response Mechanism' (Suspect Registry since 10 Sep 2024: 30.48 lakh suspect identifiers, "
          "32.08 lakh Layer-1 mule accounts, Rs 25,698 crore declined) ; Amit Shah (X) 12 May 2026 (I4C-RBIH MoU, AI to cull mule accounts) "
          "; Amit Shah (X) 10 Dec 2026 (I4C operations at 38 locations in 8 states, 49 arrested) ; AIR News 12 May 2026 (MoU) ; AIR News 22 "
          "Dec 2026 and Outlook India 27 Dec 2026 (BoM money spread to accounts at 57 banks; ~Rs 15 crore, then ~Rs 21 crore frozen) ; "
          "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2287674&reg=48&lang=2 ; https://x.com/AmitShah/status/2054148037451333948 ; "
          "https://x.com/AmitShah/status/2130946813264032113 ; https://newsonair.gov.in/cyber-crime-coordination-sign-mou-with-rbi-to-curtail-mule-accounts/ ; "
          "https://newsonair.gov.in/pune-police-detains-6-persons-in-connection-with-cyberattack-on-bank-of-maharashtra/")
S_PEOPLE = ("PIB 22 Jul 2026 (NCRP FY 2023-24 to 2025-26: 53,87,905 complaints, 1,81,271 FIRs, Rs 56,087 crore reported, Rs 9,079 crore "
            "lien, Rs 206 crore refunded; CFCFRMS to 30 Jun 2026: Rs 11,158 crore saved, 32.80 lakh complaints) ; PIB 21 Jul 2026 (MoS Home "
            "Bandi Sanjay Kumar, Lok Sabha: 2021-2025 more than 65.89 lakh complaints, Rs 55,050 crore reported) ; Sarkaritel 24 Jul 2026 "
            "(same MHA/I4C figures) ; Narendra Modi (X) and PMO India (X) 27 Oct 2024 Mann Ki Baat on digital arrest ; Ministry of Information "
            "and Broadcasting (X) 5 Dec 2026 ('no legal process known as digital arrest') ; "
            "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2287674&reg=48&lang=2 ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2287039&reg=48&lang=2 ; "
            "https://www.sarkaritel.com/national-cyber-crime-reporting-portal-saves-11158-crore/ ; "
            "https://x.com/PMOIndia/status/1850414995655340415 ; https://x.com/MIB_India/status/2129191559510048994")
S_STEPS = ("Narendra Modi (X) 27 Oct 2024 (Mann Ki Baat: 'Stop, think, take action'; no agency questions people on phone or video calls; "
           "1930) ; PMO India (X) 27 Oct 2024 cards ; Amit Shah (X) 11 Feb 2025 (Consultative Committee: use AI to shut mule accounts; "
           "PM's mantra) and 17 Jun 2026 (1930 review: AI and IVR call centres, time-bound SOP, cull mule accounts) ; PIB India (X) 18 Jun 2026 "
           "; RBI Annual Report 2025-26 via Business Standard and Outlook Business (FY26 bank frauds 10,114 cases, Rs 48,021 crore; legacy "
           "cases Rs 30,199 crore) ; https://x.com/narendramodi/status/1850506408971669920 ; https://x.com/AmitShah/status/2067260616524607861 ; "
           "https://x.com/AmitShah/status/1889256368986902552 ; https://x.com/PIB_India/status/2067469305550348742 ; "
           "https://www.business-standard.com/industry/banking/bank-fraud-cases-halve-but-value-climbs-to-48-000-crore-rbi-data-126052900631_1.html ; "
           "https://www.outlookbusiness.com/news/financial-institutions-report-over-10000-cases-of-fraud-involving-48000-cr-in-fy26-rbi-data")
S_RULES = ("RBI press release 24 Jun 2026 / Responsible Business Conduct Third Amendment Directions 2026 as summarised by PKS Legal and "
           "Cause and Clause (transactions from 1 Jan 2027: bank at fault – zero liability; third-party breach – zero if reported within five "
           "calendar days; compensation 85% of net loss up to Rs 25,000 for losses up to Rs 50,000, once in a lifetime; 45 days to resolve) ; "
           "BeInCrypto 25 Dec 2026 (framework from 1 Jan 2027; 45 days vs 90; December thefts under the old rules) ; UNI (X) and businessline "
           "6 Feb 2026 (Governor Sanjay Malhotra announced the up to Rs 25,000 compensation) ; Outlook India and ThePrint Oct 2026 (CPI(M) MP "
           "A A Rahim seeks independent probe into SBI data leak) ; Moneylife / Internet Freedom Foundation (customers not informed) ; "
           "https://www.pkslegalfirm.com/guides/rbi-online-fraud-refund-rules-2027/ ; "
           "https://www.causeandclause.com/rbi-digital-payment-fraud-liability-rules-january-2027-india/ ; "
           "https://beincrypto.com/indian-banks-cyberattacks-rbi-fraud-rules/ ; https://x.com/uniindianews/status/2019712686343508242 ; "
           "https://www.outlookindia.com/national/cpi-m-mp-seeks-probe-into-alleged-sbi-data-leak ; "
           "https://theprint.in/india/cpim-mp-seeks-probe-into-alleged-sbi-data-leak/3078716/ ; "
           "https://www.moneylife.in/article/sbi-data-leak-3897-customer-records-found-in-preliminary-analysis-iff-says-customers-not-informed/81988.html")
S_YOU = ("CyberDost I4C (X) 1 Jan 2026 (Joint CP Rajneesh Gupta, IFSO Delhi Police: first steps after a fraud, 1930) ; State Bank of India (X) "
         "1 Jun 2026 ('jumped deposit' scam advisory) ; CBI (X) 7 Jul 2026 alert ; RBI framework (five days) as above ; "
         "https://x.com/Cyberdost/status/2006674910987604213 ; https://x.com/TheOfficialSBI/status/2061421832197321124 ; "
         "https://x.com/CBIHeadquarters/status/2074466399880364509 ; https://www.pkslegalfirm.com/guides/rbi-online-fraud-refund-rules-2027/ ; "
         "https://newsonair.gov.in/pune-police-detains-6-persons-in-connection-with-cyberattack-on-bank-of-maharashtra/")

CH = [
 ch("INDIA", "Pune", "Ninety-two crore in four days", "Act one. Ninety-two crore in four days.",
    "Rs 92.54 CR", "moved out in four days", ["A government bank", "1,113 transfers", "57 banks"], S_HEIST, [
   ("For four days, money kept leaving a set of accounts at a government bank in Pune, and nobody inside the bank pressed stop.", ("v_pmgfx", 25)),
   ("The bank was Bank of Maharashtra, and the accounts belonged to big institutional customers.", FX(type="title", kicker="Pune • four days", text="Bank of Maharashtra")),
   ("Police say the attackers got into the bank's corporate payment platform.", ("v_pmgfx", 63)),
   ("They got past the two safety locks every big payment must clear: a second officer's approval, and a one-time password.", FX(type="title", kicker="Two locks broken", text="Maker-checker • OTP")),
   ("Then they made one thousand one hundred and thirteen transfers, into accounts at fifty-seven different banks.", FX(type="number", value=1113, label="unauthorised transfers", sub="into accounts at 57 banks • Pune police", kicker="The heist")),
   ("The total was ninety-two crore and fifty-four lakh rupees.", FX(type="number", value=92.54, dec=2, prefix="Rs ", suffix=" CR", label="moved out of the bank", sub="14 to 17 December 2026", kicker="Total")),
   ("Police say about fifty-one crore rupees of it was pulled out as cash, across thirteen states and union territories.", FX(type="number", value=51, prefix="Rs ", suffix=" CR", label="withdrawn as cash, about", sub="13 states and union territories • Pune police", kicker="Cash")),
   ("Most of it came from the account of Maharashtra's rural roads scheme, more than eighty-six crore rupees.", FX(type="ring", value=93, suffix="%", label="came from the rural roads scheme's account", sub="more than Rs 86 crore", kicker="Hit hardest")),
   ("About three and a half crore rupees came from an account of the cricket board, the BCCI.", FX(type="number", value=3.5, dec=1, prefix="Rs ", suffix=" CR", label="from a BCCI account, about", sub="the board says it lost nothing", kicker="Also hit")),
   ("The bank told the stock exchanges it had found a cyber security incident, and its share price fell more than six per cent in a day.", "rbi_card"),
   ("The bank says it has put the money back into the accounts that were hit, so those customers are whole.", FX(type="title", kicker="The bank says", text="Money restored to the accounts")),
   ("Pune police have questioned about thirty people, frozen about twenty crore rupees, and made their first two arrests.", FX(type="versus", title="Stolen vs frozen", left=["92.5", "RS CR MOVED"], right=["~20", "RS CR FROZEN"], note="Pune police • first two arrests")),
   ("But Bank of Maharashtra was not alone.", ("v_pmgfx2", 4.5)),
   ("Within days, more Indian banks had something to disclose.", FX(type="title", kicker="Then", text="One bank, then another")),
 ]),
 ch("INDIA", "Mumbai and Chennai", "A week of alarms", "Act two. A week of alarms.",
    "6+ BANKS", "disclosed incidents", ["Bank of India", "Indian Bank", "Not one attack"], S_WEEK, [
   ("On Christmas Eve, Bank of India filed a short notice with the stock exchanges.", "rbi_meet"),
   ("It had detected an attempted cyber incident in its internet banking, and suspected that some customers' login details were stolen.", FX(type="title", kicker="Bank of India", text="Attempted cyber incident")),
   ("So it stopped online fund transfers, new payees and QR payments, while customers could still log in and see their money.", ("v_pmblock", 12)),
   ("The bank said its operations were not materially affected, and that it was treating the matter with the utmost seriousness.", "fm_meet2"),
   ("At Indian Bank, internet banking went dark for several days, before it came back on the twenty-third.", FX(type="number", value=1.2, dec=1, suffix=" CR", label="internet banking customers hit", sub="down for days • mobile app kept working", kicker="Indian Bank")),
   ("The bank called it a precautionary security maintenance exercise, and said it had upgraded its firewalls.", FX(type="quote", text="A precautionary security maintenance exercise.", name="Indian Bank", role="Statement • 23 December 2026")),
   ("Punjab and Sind Bank disclosed an attempted attack, and said its first checks found no money lost.", "fm_meet3"),
   ("CSB Bank found unauthorised transactions in some accounts, and paused some digital services.", ("v_pmgfx", 12)),
   ("Earlier, Kotak Mahindra Bank had found suspicious activity in its cloud systems.", FX(type="timeline", title="A month of disclosures", items=[["14 Dec", "Kotak, BoM"], ["22 Dec", "Punjab & Sind"], ["23 Dec", "Indian Bank back"], ["24 Dec", "Bank of India, CSB"]], active=4)),
   ("And in October, State Bank of India said three thousand eight hundred and ninety-seven customer records had turned up on the dark web.", FX(type="number", value=3897, label="SBI customer records found on the dark web", sub="October 2026 • probe launched", kicker="SBI")),
   ("That makes at least six lenders with some kind of cyber incident in about two months.", FX(type="number", value=6, suffix="+", label="Indian lenders reporting cyber incidents", sub="October to December 2026", kicker="Count")),
   ("So far, nothing shows that one group is behind all of them.", ("f_mib", 34)),
   ("For customers, the result felt the same: apps that would not send money, and a nagging question about whether their savings were safe.", ("v_sbi", 0)),
   ("But the people who guard India's banks had been warning about this kind of attack for months.", "fm_meet"),
 ]),
 ch("INDIA", "New Delhi and Pune", "The machine that hacks", "Act three. The machine that hacks.",
    "9.18 LAKH", "attacks on banks in 18 months", ["The April meeting", "AI-assisted attacks", "Six hours to report"], S_AI, [
   ("Rewind to April.", FX(type="title", kicker="23 April 2026", text="A meeting in New Delhi")),
   ("Finance Minister Nirmala Sitharaman and Electronics and IT Minister Ashwini Vaishnaw called in the heads of India's banks.", "fm_meet"),
   ("The worry was new artificial intelligence models that could find weak spots in software, and be misused to attack them.", "fm_meet2"),
   ("India's cyber agency, CERT-In, the Reserve Bank and the payments body NPCI were in the room.", "fm_meet3"),
   ("The next day, at a State Bank office in Pune, the Finance Minister said it plainly.", ("v_fm", 14)),
   ("What we have done so far to protect customers may not be sufficient, she said, and banks need something new and far more versatile.", FX(type="quote", text="We need something new and something far more versatile to counter the newer threats which are likely to come.", name="Nirmala Sitharaman", role="Union Finance Minister • Pune, 24 April 2026")),
   ("The numbers explain the worry.", "fm_sbi"),
   ("CERT-In detected and stopped more than nine lakh cyber incidents aimed at Indian banks in eighteen months.", FX(type="number", value=9.18, dec=2, suffix=" LAKH", label="cyber incidents against banks, detected and stopped", sub="January 2025 to June 2026 • CERT-In", kicker="Attacks")),
   ("That was five point seven lakh in twenty twenty-five, and three point four eight lakh in just the first half of twenty twenty-six.", FX(type="versus", title="Incidents against banks", left=["5.70L", "2025"], right=["3.48L", "H1 2026"], note="CERT-In • government data in Parliament")),
   ("In November, the Home Ministry's cyber crime centre warned of attacks run by AI agents against banks and fintech firms.", "hm_cc2"),
   ("Banks must now report an incident to CERT-In, and to the Reserve Bank, within six hours of finding it.", FX(type="number", value=6, label="hours to report a cyber incident", sub="to CERT-In and to the RBI", kicker="The rule")),
   ("On the fourteenth of December, as the Pune heist was under way, the Reserve Bank met top bank executives and asked for specialist cyber teams.", "rbi_gov"),
   ("But stealing the money is only half of a cyber heist.", ("v_pmgfx2", 14)),
   ("The other half is making it disappear.", FX(type="title", kicker="The next step", text="Where does the money go?")),
 ]),
 ch("INDIA", "Across India", "Follow the money", "Act four. Follow the money.",
    "32 LAKH", "mule accounts flagged", ["Mule accounts", "A suspect registry", "AI against AI"], S_MULE, [
   ("Follow the ninety-two crore, and it does not go to one account.", FX(type="title", kicker="Follow the money", text="1,113 transfers, 57 banks")),
   ("It is split and split again, through accounts at dozens of banks, and much of it is pulled out as cash.", ("v_sp", 0)),
   ("Those in-between accounts are called mule accounts.", FX(type="title", kicker="The middlemen", text="Mule accounts")),
   ("Many belong to ordinary people who rent out their account, or sell their bank details, for a small fee.", ("v_sp", 22)),
   ("That is why the police in Pune had to trace tens of thousands of accounts to freeze just a part of the money.", FX(type="number", value=65000, label="accounts traced by investigators", sub="Bank of Maharashtra case • Pune police", kicker="The trail")),
   ("Since twenty twenty-four, the Home Ministry's cyber crime centre has run a suspect registry with the banks.", "hm_cc"),
   ("By the middle of this year, it had shared more than thirty-two lakh suspected mule accounts with banks and payment firms.", FX(type="number", value=32.08, dec=2, suffix=" LAKH", label="suspected mule accounts shared with banks", sub="Suspect Registry • to 30 June 2026", kicker="Mules")),
   ("Payments worth twenty-five thousand six hundred and ninety-eight crore rupees were declined because of it.", FX(type="number", value=25698, prefix="Rs ", suffix=" CR", label="transactions declined", sub="Suspect Registry • Home Ministry", kicker="Blocked")),
   ("In May, the centre signed an agreement with the Reserve Bank's innovation hub to use AI to spot hidden mule accounts.", ("v_pmblock", 4.8)),
   ("Home Minister Amit Shah called mule accounts a big hurdle in curbing cyber crime.", "hm_1930"),
   ("In December, the centre and state police raided thirty-eight places in eight states, and arrested forty-nine people.", FX(type="number", value=49, label="arrested in one cyber crime crackdown", sub="38 locations • 8 states • I4C", kicker="Crackdown")),
   ("Agencies have blocked lakhs of SIM cards, phones and bank accounts used in fraud.", ("v_pmblock", 14.4)),
   ("Yet for most Indians, the bigger danger is not a hacked bank.", ("v_pmgfx", 0)),
   ("It is a phone call.", FX(type="title", kicker="The bigger danger", text="A phone call")),
 ]),
 ch("INDIA", "Across India", "The bigger theft", "Act five. The bigger theft.",
    "Rs 56,087 CR", "lost in 3 years", ["53 lakh complaints", "Money saved", "Digital arrest"], S_PEOPLE, [
   ("The bank heists make headlines, but most cyber fraud in India happens one person at a time.", "pib_parl"),
   ("In three years, the national cyber crime portal received nearly fifty-four lakh complaints of cyber fraud.", FX(type="number", value=53.87, dec=2, suffix=" LAKH", label="cyber fraud complaints", sub="2023-24 to 2025-26 • national portal", kicker="Complaints")),
   ("That is nearly five thousand complaints every single day.", FX(type="number", value=4920, label="cyber fraud complaints a day, on average", sub="three years • national portal", kicker="Every day")),
   ("The money lost in those complaints came to fifty-six thousand and eighty-seven crore rupees.", FX(type="number", value=56087, prefix="Rs ", suffix=" CR", label="lost to cyber fraud, as complained", sub="three years • Home Ministry", kicker="Losses")),
   ("About nine thousand crore rupees of it was frozen in time, but only about two hundred crore had actually been returned to victims.", FX(type="versus", title="Rs crore, three years", left=["9,079", "FROZEN"], right=["206", "RETURNED"], note="Home Ministry • reply in Parliament")),
   ("Quick reporting does work: the system linked to the helpline has saved more than eleven thousand crore rupees from going to fraudsters.", FX(type="number", value=11158, prefix="Rs ", suffix=" CR", label="saved through quick reporting", sub="to 30 June 2026 • 32.8 lakh complaints", kicker="Saved")),
   ("The cruellest trick is what police call the digital arrest.", ("v_pmgfx", 0)),
   ("A caller on a video call poses as a police officer, a CBI officer or even a Reserve Bank official.", "pmo_1"),
   ("He says your phone or your Aadhaar was used in a crime, and that you are now under arrest, on camera.", ("v_pmgfx", 12.6)),
   ("Victims are kept on the call for hours, scared into silence, until they transfer their savings.", "cbi_card"),
   ("Some are told not to speak to anyone, not even their own family, until the so-called investigation is over.", ("f_mib", 30)),
   ("People of every age and every background have lost lakhs of rupees this way.", "pmo_3"),
   ("There is no such thing in Indian law as a digital arrest.", FX(type="title", kicker="The truth", text="No such thing as a digital arrest")),
   ("The government's own explainer puts it simply.", ("f_mib", 0)),
 ]),
 film("New Delhi", "There is no digital arrest", "The Information and Broadcasting Ministry explains how the digital arrest scam works.", "f_mib", 0, 72,
      "In this official video, the Ministry of Information and Broadcasting explains how fraudsters on a video call pose as police or CBI officers, show fake documents and keep victims isolated, and says that digital arrest is not a legal procedure in India, that police never arrest anyone or ask for money on a video call, and that victims should call nineteen thirty or report at cybercrime dot gov dot in.",
      S_PEOPLE, tag="OFFICIAL FILM"),
 ch("INDIA", "New Delhi", "Stop. Think. Take action.", "Act six. Stop. Think. Take action.",
    "1930", "cyber fraud helpline", ["The PM's three steps", "A faster helpline", "Banks' own record"], S_STEPS, [
   ("Prime Minister Narendra Modi took the digital arrest scam to his monthly radio programme, Mann Ki Baat.", "pmo_2"),
   ("He played a recording of a real scam call, and then gave the country three steps.", FX(type="title", kicker="The PM's mantra", text="Stop • Think • Take action")),
   ("Stop: when the call comes, do not panic, and do not share anything.", ("v_pmgfx", 63)),
   ("Think: no government agency questions people on a video call, or asks for money.", "pmo_3"),
   ("Take action: call nineteen thirty, report at cybercrime dot gov dot in, and tell your family and the police.", FX(type="number", value=1930, label="national cyber fraud helpline", sub="or cybercrime.gov.in", kicker="Dial")),
   ("If you can, take a screenshot or a recording of the call, because it helps the police.", ("v_pmgfx2", 14)),
   ("Home Minister Amit Shah has asked for that helpline's call centres to be modernised with AI and quicker responses.", "hm_1930b"),
   ("He wants a time-bound response to every call, so that stolen money can be stopped and returned to victims quickly.", "hm_1930"),
   ("His ministry has also been told to spread the Prime Minister's three steps across the country.", "pib_1930"),
   ("The banks' own records show where the big money goes.", "rbi_sg"),
   ("In the last financial year, banks declared frauds worth forty-eight thousand crore rupees, mostly in loans, and much of it from cases years old.", FX(type="number", value=48021, prefix="Rs ", suffix=" CR", label="bank frauds declared in 2025-26", sub="10,114 cases • RBI annual report", kicker="Bank frauds")),
   ("Fraud on cards and internet banking is a small share of that value, but it touches far more people.", FX(type="title", kicker="Small value, many victims", text="Cards • UPI • Net banking")),
   ("The Prime Minister's own words are the simplest guide.", ("f_pm", 0)),
 ]),
 film("Mann Ki Baat", "Stop, think, take action", "Prime Minister Narendra Modi's three steps against the digital arrest scam.", "f_pm", 0, 62,
      "In this official video, Prime Minister Narendra Modi tells listeners of Mann Ki Baat not to give personal information to anyone and to take a screenshot or a recording, that no government agency makes such threats on a phone or video call or asks for money, and that the third step is to take action: dial the national cyber helpline nineteen thirty, report on cybercrime dot gov dot in, and tell your family and the police.",
      S_STEPS, tag="IN THEIR OWN WORDS", speaker={"name": "Narendra Modi", "role": "Prime Minister • Mann Ki Baat"}),
 ch("INDIA", "Your bank", "Your money, your rights", "Act seven. Your money, your rights.",
    "5 DAYS", "to report a fraud", ["Zero liability", "Up to Rs 25,000", "Report fast"], S_RULES, [
   ("So, if a bank is hacked, or you are tricked, who pays?", FX(type="title", kicker="The question", text="Who pays?")),
   ("New Reserve Bank rules answer that, for transactions from the first of January twenty twenty-seven.", "rbi_gov"),
   ("If the bank is at fault, for example its systems were breached, you pay nothing, even if you never complained.", FX(type="title", kicker="Bank at fault", text="Zero liability")),
   ("If the breach was somewhere else, and neither you nor the bank was careless, you pay nothing if you report within five days.", FX(type="number", value=5, label="days to report, for zero liability", sub="third-party breach • from 1 January 2027", kicker="The clock")),
   ("Even if you were tricked into sharing an OTP, there is now some help.", ("v_sbi", 20)),
   ("For losses up to fifty thousand rupees, you can get back eighty-five per cent, up to twenty-five thousand rupees, once in your lifetime.", FX(type="number", value=25000, prefix="Rs ", label="most you can get back, once in a lifetime", sub="85% of losses up to Rs 50,000", kicker="Help")),
   ("Banks must settle a fraud complaint within forty-five days, half the old limit.", FX(type="versus", title="Days to settle a fraud complaint", left=["90", "OLD RULE"], right=["45", "NEW RULE"], note="Domestic fraud • RBI")),
   ("Governor Sanjay Malhotra first announced the compensation plan in February.", "rbi_sg"),
   ("Not everyone is satisfied with how banks have handled the breaches.", FX(type="title", kicker="The other side", text="Who tells the customer?")),
   ("A Rajya Sabha member, A A Rahim, has asked for an independent probe into the SBI data leak.", FX(type="quote", text="An independent probe into the alleged SBI data leak.", name="A A Rahim", role="Rajya Sabha MP • letter to the Finance Minister")),
   ("And digital rights groups ask why customers were not told directly that their data was exposed.", "fm_sebi"),
   ("Here is what you can do today: turn on SMS alerts, never share an OTP, PIN or password, and never install an app from a link.", "cbi_card"),
   ("And if money leaves your account, every minute counts.", ("f_jcp", 10)),
   ("A senior officer from the Delhi Police cyber unit explains why.", ("f_jcp", 0)),
 ]),
 film("New Delhi", "The first minutes", "A Delhi Police cyber crime officer on what to do right after a fraud.", "f_jcp", 0, 56,
      "In this official video, Joint Commissioner of Police Rajneesh Gupta of the Delhi Police cyber unit says that after a cyber fraud you should immediately call nineteen thirty, note the suspect's account number, the date and the time of the transaction, and report it, because the sooner the complaint is made, the more of the money can be stopped.",
      S_YOU, tag="IN THEIR OWN WORDS", speaker={"name": "Rajneesh Gupta", "role": "Joint Commissioner of Police, IFSO, Delhi Police"}),
]

if __name__ == "__main__":
    d = feature(8, "bank_cyber_attacks", "Under attack: is your money safe in India's banks?", "VNN Special",
                "In just four days, someone moved ninety-two crore rupees out of a government bank, in more than a thousand transfers, to accounts at fifty-seven banks. Within days, more Indian banks disclosed cyber incidents of their own. In this VNN Special: how the heist worked, how the government and the Reserve Bank are fighting back, and the new five-day rule that decides who pays when your money is stolen.",
                CH, MEDIA, youtube={
                    'title': "Bank Cyber Attacks Explained: Rs 92 Crore Bank of Maharashtra Heist, Is Your Money Safe? | VNN Special",
                    'hook': 'IS YOUR MONEY SAFE?', 'hook2': 'RS 92 CRORE IN 4 DAYS',
                    'first': "Rs 92.54 crore moved out of Bank of Maharashtra in four days through 1,113 transfers; Bank of India, Indian Bank, CSB Bank and others then reported cyber incidents. We explain how the heist worked, mule accounts, CERT-In and RBI action, digital arrest scams, and RBI's new five-day zero-liability rule from 1 January 2027.",
                    'tags': ['bank cyber attack', 'Bank of Maharashtra cyber fraud', 'Rs 92 crore fraud', 'Bank of India cyber attack', 'Indian Bank outage', 'SBI data leak', 'cyber attack on Indian banks', 'RBI new rules fraud', 'zero liability RBI', 'Rs 25000 compensation RBI', 'digital arrest scam', '1930 cyber helpline', 'mule accounts', 'CERT-In', 'is my money safe in bank', 'cyber fraud India explained'],
                    'hashtags': ['#BankCyberAttack', '#CyberFraud', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (28 Dec 2026): bank cyber attacks ≈ 13M – Ravish Kumar Official 3.25M/3 d; Pushkar Raj Thakur 1.89M/1 d; CryptoWala 'Bank of India Under Attack: 6 Indian Banks Hit in 1 Month' 1.52M/3 d; The Deshbhakt 'AI-powered Cyberattacks Being Used To Rob Banks?' 1.35M/1 d; NDTV India 1.22M/5 d; Pudhari 'Bank of Maharashtra Cyber Attack' 0.95M/6 d",
                })
    d["feature"].update(made="28 Dec 2026", facts_as_of="28 Dec 2026 (Bank of Maharashtra case: first arrests 27 Dec 2026; Bank of India filing 24 Dec; Indian Bank restored 23 Dec; RBI customer-liability directions for transactions from 1 Jan 2027; I4C/PIB data to 30 Jun 2026; CERT-In data Jan 2025-Jun 2026)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "8_bank_cyber_attacks.json"), "w"), ensure_ascii=False, indent=1)
