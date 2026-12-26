"""VNN Special 6 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: the Banking Corporate Governance Reforms Bill, 2026 – who will own India's public sector banks. The Bill (listed for
introduction in the Lok Sabha on 24 Dec 2026 by Finance Minister Nirmala Sitharaman; amends the State Bank of India Act 1955
and the Banking Companies (Acquisition and Transfer of Undertakings) Acts 1970 and 1980) would raise the foreign investment
ceiling in the 12 public sector banks from 20% to a level the Centre notifies, not above 49%; the government keeps majority
ownership; RBI approval for any non-government holding of 5% or more; foreign voting rights reportedly capped at 10%; smaller
boards with at least one woman independent director; MD/CEO up to 5 years, max 10; workman and officer directors removed; SBI
local boards abolished. Parliamentary Affairs Minister Kiren Rijiju told the Rajya Sabha on 23 Dec it will go to a standing
committee ("we will never do anything like bulldozing"). Objections: Congress ("a prelude to privatisation"; MPs Karti
Chidambaram, Saptagiri Ulaka), bank unions (AISBOF circular 117/2026: black badges, possible strike). Background: 14 banks
nationalised 19 Jul 1969 and six on 15 Apr 1980 (RBI history); GNPA peak 14.58% in Mar 2018 (PIB); recapitalisation
Rs 3.19 lakh crore 2014-15 to 2018-19 (PIB); 27 PSBs (2017) → 12 (1 Apr 2020); FY26 profit Rs 1.98 lakh crore, GNPA 1.93%
(PIB 12 May 2026); H1 FY27 profit Rs 1,09,540 crore (+16.9%), GNPA 1.69%, business Rs 301.6 lakh crore (Finance Ministry 18 Nov
2026, DFS (X)). Deposit insurance Rs 5 lakh per depositor per bank since 4 Feb 2020 (DICGC; no change notified).

Slot 6 replaces Special 6 'Navy Day' (made 3 Dec 2026, off air since ~11 Dec, retired by the 14 Dec fresh-news decision, never
uploaded; its master stays in git history; Kannada already has its version). Slot 2 (SpiceJet) and slot 3 (India-US deal) are
off air / leaving but NOT on YouTube yet, so they are not overwritten.

Trend signal (24 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): PSU bank / banking reforms bill ≈ 3M –
Apni Pathshala 'संसद में फिर कानून बदलने की तैयारी | Winter Session' 1.13M/2 d; UPSC Wallah 'Banking Reforms Bill Explained!'
668K/2 d; Ankit Avasthi Insights 'Modi Government's Big Banking Reform! PSU Banks, FDI Rules & New Banking Bill 2026' 549K/1 d;
Masth Magaa 'ಸರ್ಕಾರಿ ಬ್ಯಾಂಕ್‌ಗಳಿಗೆ ದೊಡ್ಡ ಸರ್ಜರಿ' 265K/4 d; Clear Talks with Pinky 206K/6 d; Kumudam 164K/4 d; The Wire
(Prashant Bhushan) 142K/4 d; Current Affairs Funda 132K/6 d. X: 'Banking Corporate Governance' video posts from ET Now,
Fortune India, The Wire, IANS, CNBC-TV18 (outlets – leads only). Bigger this week but not chosen: Jaishankar 'Fragile Five'
interview (CNN-News18 6.6M – outlet interview), Avengers Doomsday (film), IND v SL (sport), Chhattisgarh Assembly protest
(1.9M, contested, police case), Nepal arms request (no official Indian voice yet), gold price slump (small moves).

Voices (owner's own uploads on X – Nirmala Sitharaman Office – contact sheets looked at, speech by faster-whisper). Downloaded
from video.twimg.com (HLS), trimmed, re-encoded under 3.8 MB, re-hosted in english/features/films/ (bk_*.mp4):
 - 18 Aug 2026 PSB Confluence, New Delhi (status 2089725354353312125), 25.0-80.6 s: PSBs and priority-sector credit.
 - 26 Aug 2026 Toronto business reception (status 2092462500545737063), 81.8-123.8 s ("not even one bank … net NPA … not below
   one per cent … healthiest position … reform them, bring professionalisation") and 186.8-215.9 s ("a great lot of investment
   happening in the banking sector … inviting a lot of international interest … GIFT City").
 - 18 Aug 2026 PSB Confluence (status 2089727092531531989), 8.0-42.0 s: PSBs' advantages "few institutions can replicate".
 - 18 Aug 2026 PSB Confluence closing (status 2089733155171516594), 0-37.0 s: "ability to transform … greater ambition,
   competitiveness and leadership … Viksit Bharat".
No owner-uploaded speaking clip of the Bill's introduction, of Kiren Rijiju's 23 Dec statement or of the Congress MPs exists on X
(only outlet clips: ET Now, IANS, The Wire – banned) and Sansad TV's YouTube needs a sign-in check from the cloud → their words
are quote cards. Photos: Sansad TV (X) Lok Sabha list of business 24 Dec (the Bill for introduction), Lok Sabha chamber; Lok Sabha
Secretariat (X); Nirmala Sitharaman Office (X) PSB Confluence and Sikkim/Andhra review/outreach photos, PSB employees'
delegation; Finance Ministry (X) Sikkim review; Bank of Baroda and PNB (X) branches, Kisan Melas, village camps; RBI (X).
No outlet clips, no newspaper clippings, no AI-made infographics (DFS's 28 Nov images are marked 'Made with AI' – not used)."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
NSO = "Nirmala Sitharaman Office (X) • File photo"
MEDIA = {
    # --- films (owner's own X videos, trimmed, re-hosted unchanged) ---
    "f_history": {"image": FILMS.format("bk_history.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_health": {"image": FILMS.format("bk_health.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • Toronto"},
    "f_interest": {"image": FILMS.format("bk_interest.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • Toronto"},
    "f_strengths": {"image": FILMS.format("bk_strengths.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_transform": {"image": FILMS.format("bk_transform.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    # --- Parliament ---
    "ls_list": {"image": X.format("HaR8DDgaEAAdN2z"), "credit": "Sansad TV (X) • Lok Sabha list of business"},
    "ls_list1": {"image": X.format("HaR8CigawAAEcqa"), "credit": "Sansad TV (X) • Lok Sabha list of business"},
    "ls_house": {"image": X.format("HaPAP5ObYAENxJ4"), "credit": "Sansad TV (X) • File photo • Lok Sabha"},
    "ls_chair": {"image": X.format("HaR_Ax-bwAAsVkZ"), "credit": "Sansad TV (X) • File photo • Lok Sabha"},
    "ls_begins": {"image": X.format("HaR8lm_bEAA6jD2"), "credit": "Lok Sabha Secretariat (X) • Winter Session"},
    "rs_chair": {"image": X.format("HaR_DTPakAAPFrI"), "credit": "Sansad TV (X) • File photo • Rajya Sabha"},
    # --- Finance Minister / Finance Ministry ---
    "psb_podium": {"image": X.format("HQAY24jbcAATGKQ"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_podium2": {"image": X.format("HP51NW6awAEWgYH"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_hall": {"image": X.format("HP51TUlbIAAkYx2"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_hall2": {"image": X.format("HQAbV4sasAEZEqh"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_panel": {"image": X.format("HQAY7aWbsAAifIE"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_dais": {"image": X.format("HP51Seua0AA409w"), "credit": NSO + " • PSB Confluence 2026"},
    "dfs_podium": {"image": X.format("HQAaJsKa8AAOPHH"), "credit": NSO + " • Department of Financial Services"},
    "dfs_board": {"image": X.format("HP51McLacAAJtVm"), "credit": NSO + " • Department of Financial Services"},
    "sk_review": {"image": X.format("HZUokCPaIAAxsAz"), "credit": NSO + " • PSB review, Sikkim"},
    "sk_table": {"image": X.format("HZUokCSawAA2YgU"), "credit": NSO + " • PSB review, Sikkim"},
    "sk_table2": {"image": X.format("HZUokCZbkAEDkEz"), "credit": NSO + " • PSB review, Sikkim"},
    "fm_sk": {"image": X.format("HZWWASZbwAIvPKr"), "credit": "Ministry of Finance (X) • File photo • PSB review, Sikkim"},
    "fm_sk2": {"image": X.format("HZWWHmlakAAgVXp"), "credit": "Ministry of Finance (X) • File photo • PSB review, Sikkim"},
    "outreach": {"image": X.format("HNa_L37acAAjaQc"), "credit": NSO + " • Credit outreach, Andhra Pradesh"},
    "outreach_tbl": {"image": X.format("HNa_NhzaYAA7g-1"), "credit": NSO + " • Credit outreach, Andhra Pradesh"},
    "staff": {"image": X.format("HRnSBadbYAAP5r_"), "credit": NSO + " • PSB employees' delegation"},
    "staff2": {"image": X.format("HRnSCRSb0AAynCL"), "credit": NSO + " • PSB employees' delegation"},
    # --- banks' own pictures ---
    "bob_village": {"image": X.format("HZ5UhIUaEAAGG2F"), "credit": "Bank of Baroda (X) • File photo • Vadodara district"},
    "bob_kisan": {"image": X.format("HZk9VopbUAA9j7l"), "credit": "Bank of Baroda (X) • File photo • Kisan Mela"},
    "bob_kisan2": {"image": X.format("HZFX5MMbcAAOEuU"), "credit": "Bank of Baroda (X) • File photo • Kisan Mela"},
    "bob_branch": {"image": X.format("HZP8iv6bQAAP9dB"), "credit": "Bank of Baroda (X) • File photo • New branch, Odisha"},
    "bob_women": {"image": X.format("HZpP03LbcAEgSy1"), "credit": "Bank of Baroda (X) • File photo • Customer outreach"},
    "pnb_branch": {"image": X.format("HaN8cWOaUAA7IQ-"), "credit": "Punjab National Bank (X) • File photo • Amritsar"},
    "pnb_door": {"image": X.format("HY746-QaoAABvML"), "credit": "Punjab National Bank (X) • File photo"},
    "rbi": {"image": X.format("HaRz5P2boAA6CBl"), "credit": "Reserve Bank of India (X) • File photo"},
}

def FX(**k): return {"fx": k}

S_BILL = ("Lok Sabha List of Business 24 Dec 2026 via Sansad TV (X) ('Bill for Introduction: The Banking Corporate Governance Reforms "
          "Bill, 2026') ; ANI 24 Dec 2026 (Sitharaman to introduce the Bill; amends SBI Act 1955 and the 1970 and 1980 Acts) ; Zee Business "
          "24 Dec 2026 (FDI cap 20% to 49%) ; Shoonya 22 Dec 2026 (ceiling a percentage notified by the Centre that 'shall not exceed 49%'; "
          "RBI prior approval for 5% or more; woman independent director) ; NationPress 23 Dec 2026 (Kiren Rijiju in the Rajya Sabha: "
          "referred to a standing committee, 'we will never do anything like bulldozing'; Bill will not pass before 30 Dec; Congress MPs "
          "Karti Chidambaram and Saptagiri Ulaka) ; Daily Financial 24 Dec 2026 (foreign voting rights reportedly capped at 10%; government "
          "51%+) ; https://www.aninews.in/news/national/general-news/finance-minister-sitharaman-to-introduce-banking-reforms-bill-move-three-gst-bills-for-passage-in-lok-sabha20261224083107/ ; "
          "https://www.zeebiz.com/india/news-nirmala-sitharaman-banking-reforms-bill-2026-psb-fdi-limit-49-percent-407607 ; "
          "https://shoonya.com/blog/banking-corporate-governance-reforms-bill-2026-key-provisions-explained/ ; "
          "https://www.nationpress.com/national/banking-bill-heads-to-standing-committee ; "
          "https://dailyfinancial.in/rbi-proposes-%E2%82%B950-lakh-wilful-defaulter-threshold-who-drops-off-the-list-from-april-2027-and-what-stays-exactly-the-same/ ; "
          "https://pbs.twimg.com/media/HaR8DDgaEAAdN2z?format=jpg&name=large ; Business Today 24 Dec 2026 (FM introduced the Bill; referred to the Standing Committee on Finance) ; AIR News 24 Dec 2026 (Bill sent to the Standing Committee) ; https://www.businesstoday.in/industry/banks/story/fm-introduces-banking-corporate-governance-reforms-bill-in-lok-sabha-referred-to-standing-committee-575611-2026-12-24 ; https://newsonair.gov.in/banking-corporate-governance-reform-bill-sent-to-the-parliamentary-standing-committee-for-further-scrutiny/")
S_HIST = ("RBI history chronology 1968-1985 (19 Jul 1969: 14 major banks with deposits over Rs 50 crore nationalised; Banking Companies "
          "(Acquisition and Transfer of Undertakings) Act 1970; Lead Bank Scheme Dec 1969; 15 Apr 1980: six private banks nationalised) ; "
          "PIB 12 Dec 2024 (of 1,60,501 bank branches, 1,00,686 in rural and semi-urban areas) ; Nirmala Sitharaman Office (X) 18 Aug 2026 "
          "PSB Confluence (PSBs and priority-sector credit) ; https://rbi.org.in/scripts/chro_1968.aspx ; "
          "https://rbi.org.in/history/Brief_Chro1968to1985.html ; https://pib.gov.in/PressReleasePage.aspx?PRID=2083695 ; "
          "https://x.com/nsitharamanoffc/status/2089725354353312125")
S_FIX = ("PIB 12 Dec 2024 (gross NPA of PSBs peaked at 14.58% in Mar 2018) ; Lok Sabha Unstarred Q 3598 (gross NPAs of PSBs Rs 8,95,601 "
         "crore in Mar 2018) ; PIB 24 Jul 2018 (Asset Quality Review carried out in 2015 revealed high incidence of NPAs) ; Nirmala Sitharaman Office (X) Jul 2026 credit outreach programme, Narasaraopeta (1.03 lakh accounts, Rs 3,216 crore) ; PIB 2 Jul 2019 (PSBs recapitalised by Rs 3,19,497 crore in 2014-15 to 2018-19) ; PIB 4 Mar 2020 (Cabinet "
         "approves consolidation of ten PSBs into four from 1 Apr 2020) ; DNA / Business Standard (12 PSBs from 27 in 2017) ; PIB 12 May "
         "2026 (FY 2025-26 net profit Rs 1.98 lakh crore, GNPA 1.93%, net NPA 0.39%) ; Ministry of Finance 18 Nov 2026 via Business Today "
         "and Moneylife (H1 FY27 net profit Rs 1,09,540 crore, +16.9%; GNPA 1.69%, net NPA 0.33%; business Rs 301.6 lakh crore) ; DFS (X) "
         "28 Nov 2026 ; https://pib.gov.in/PressReleasePage.aspx?PRID=2083695 ; https://eparlib.nic.in/bitstream/123456789/953685/1/AU3598.pdf ; "
         "https://pib.gov.in/PressReleasePage.aspx?PRID=1576779 ; https://pib.gov.in/PressReleasePage.aspx?PRID=1539834 ; https://pib.gov.in/PressReleasePage.aspx?PRID=1605147 ; "
         "https://www.dnaindia.com/business/report-mega-merger-of-10-state-run-banks-into-4-larger-psbs-comes-into-effect-2819234 ; "
         "https://pib.gov.in/PressReleasePage.aspx?PRID=2260203 ; "
         "https://www.businesstoday.in/industry/banks/story/psu-banks-post-record-rs-1-09-lakh-crore-profit-in-h1-fy27-bad-loans-hit-new-low-568264-2026-11-18 ; "
         "https://www.moneylife.in/article/psbs-cross-300-lakh-crore-business-mark-as-h1fy27-profit-jumps-169-percentage-to-record-110-lakh-crore/82216.html ; "
         "https://x.com/DFS_India/status/2126588471695618331 ; https://x.com/nsitharamanoffc/status/2092462500545737063")
S_WHY = ("Union Budget 2026-27 (High Level Committee on Banking for Viksit Bharat) via Yahoo Finance and The Mainstream ; Shoonya (committee "
         "set up Oct 2026, chaired by former Central Vigilance Commissioner Suresh N. Patel) ; Business Standard / Reuters Oct 2025 (12 "
         "government-owned banks, about 55% of banking sector assets; SBI 43rd in S&P Global's top 100 banks) ; Daily Financial / PSU Connect "
         "(FII holdings Sept 2026: SBI 11.07%, Bank of Baroda 10.30%, Union Bank 9.40%, PNB 6.66%; private banks 74% foreign limit) ; PIB 12 "
         "May 2026 (capital raised Rs 50,551 crore in FY26; CRAR 16.6% vs 11.5% required) ; NationPress (October 2026 report that the RBI "
         "backed raising the limit) ; https://finance.yahoo.com/news/india-proposes-committee-review-financial-123705470.html ; "
         "https://themainstream.co.in/government-weighs-higher-foreign-investment/ ; "
         "https://www.business-standard.com/industry/banking/page-7 ; https://pib.gov.in/PressReleasePage.aspx?PRID=2260203 ; "
         "https://dailyfinancial.in/rbi-proposes-%E2%82%B950-lakh-wilful-defaulter-threshold-who-drops-off-the-list-from-april-2027-and-what-stays-exactly-the-same/ ; "
         "https://x.com/nsitharamanoffc/status/2092462500545737063")
S_BOARD = ("Shoonya 22 Dec 2026 (woman independent director; smaller boards; directors with IT, fintech, risk, ESG, green finance, HR "
           "expertise; whole-time director term up to 5 years, max 10; SBI Local Boards and Local Committees abolished; Companies Act 2013) ; "
           "Daily Financial 24 Dec 2026 (SBI board: chairman, up to 4 MDs, up to 5 independent directors, up to 3 shareholder directors; "
           "non-executive chairman up to 4 years, max 8; workman and officer directors removed) ; NationPress 23 Dec 2026 ; Nirmala "
           "Sitharaman Office (X) 18 Aug 2026 PSB Confluence ; https://shoonya.com/blog/banking-corporate-governance-reforms-bill-2026-key-provisions-explained/ ; "
           "https://dailyfinancial.in/rbi-proposes-%E2%82%B950-lakh-wilful-defaulter-threshold-who-drops-off-the-list-from-april-2027-and-what-stays-exactly-the-same/ ; "
           "https://www.nationpress.com/national/banking-bill-heads-to-standing-committee ; https://x.com/nsitharamanoffc/status/2089727092531531989")
S_OBJ = ("KP IAS Academy / Goodreturns (Congress will oppose the Bill as 'a prelude to privatisation') ; NationPress 23 Dec 2026 (Karti "
         "Chidambaram, Saptagiri Ulaka; economists, former officials and bank unions sought withdrawal or referral; government: majority "
         "ownership and voting-right limits stay) ; AISBOF circular 117/2026 (government said in Dec 2025 there was no proposal; fears for "
         "rural branches, charges and minimum balances; employee directors; black badges, possible strike) ; India.com 24 Dec 2026 (opposition "
         "from Congress and bank unions) ; https://kpiasacademy.com/government-bring-banking-corporate-governance-reforms-bill/ ; "
         "https://www.goodreturns.in/news/banking-corporate-governance-reforms-bill-2026-centre-proposes-49-percent-fdi-limit-public-banks-014-1555299.html ; "
         "https://www.nationpress.com/national/banking-bill-heads-to-standing-committee ; https://aisbof.org/rece/CIRCULAR%20NO-117-2026.pdf ; "
         "https://www.india.com/news/india/winter-session-centre-to-introduce-banking-reforms-bill-today-amid-opposition-from-congress-bank-unions-8556346/")
S_YOU = ("DICGC / Business Standard 17 Feb 2025 (deposit insurance Rs 5 lakh per depositor per bank since 4 Feb 2020; increase under "
         "consideration, not notified) ; Deccan Herald (Budget 2020 raised cover from Rs 1 lakh to Rs 5 lakh) ; NationPress 23 Dec 2026 "
         "(standing committee can hear the Finance Ministry, the RBI and the banks) ; Shoonya (proposals until Parliament passes the Bill) ; "
         "Nirmala Sitharaman Office (X) 18 Aug 2026 PSB Confluence closing remarks ; "
         "https://www.business-standard.com/finance/news/govt-reviewing-proposal-to-increase-deposit-insurance-says-dfs-secy-125021700445_1.html ; "
         "https://www.deccanherald.com/business/union-budget/union-budget-2020-deposit-insurance-boosted-from-rs-1-lakh-to-rs-5-lakh-800382.html ; "
         "https://www.nationpress.com/national/banking-bill-heads-to-standing-committee ; https://x.com/nsitharamanoffc/status/2089733155171516594")

CH = [
 ch("INDIA", "New Delhi", "One line on the order paper", "Act one. One line on the order paper.",
    "20 to 49%", "foreign ceiling", ["Bill before Parliament", "Govt keeps majority", "Off to a committee"], S_BILL, [
   ("On the Lok Sabha's list of business, under the heading 'Bill for Introduction', there was just one line.", "ls_list"),
   ("The Banking Corporate Governance Reforms Bill, twenty twenty-six.", FX(type="title", kicker="Bill for introduction", text="Banking Corporate Governance Reforms Bill, 2026")),
   ("Its sponsor is Finance Minister Nirmala Sitharaman, and its target is the law that runs the State Bank of India and the nationalised banks.", ("f_strengths", 0)),
   ("It amends three Acts, from nineteen fifty-five, nineteen seventy and nineteen eighty.", FX(type="timeline", title="The laws it amends", items=[["1955", "SBI Act"], ["1970", "Bank takeover Act"], ["1980", "Bank takeover Act"]], active=3)),
   ("There is a lot in its pages, about boards, directors and tenures, but its biggest change comes down to one number.", "ls_house"),
   ("Today, foreign investors together may own at most twenty per cent of a public sector bank.", FX(type="ring", value=20, suffix="%", label="foreign ceiling in public sector banks today", sub="SBI and the nationalised banks", kicker="Today")),
   ("The Bill would let the Centre raise that ceiling to as much as forty-nine per cent.", FX(type="versus", title="Foreign investment ceiling", left=["20%", "TODAY"], right=["49%", "UP TO"], note="Level to be notified by the Centre")),
   ("The government says it keeps majority ownership and control, so it would still hold at least fifty-one per cent.", FX(type="ring", value=51, suffix="%", label="minimum stake the government keeps", sub="majority ownership and control", kicker="Control")),
   ("Anyone other than the government who wants five per cent or more of a bank would need the Reserve Bank's approval first.", FX(type="number", value=5, suffix="%", label="stake that needs RBI approval", sub="for any non-government investor", kicker="Gatekeeper")),
   ("Foreign voting rights are expected to stay capped at ten per cent.", FX(type="number", value=10, suffix="%", label="cap on foreign voting rights", sub="control stays with the government", kicker="Votes")),
   ("The opposition calls it a step toward privatisation, and bank unions have planned protests and called on members of Parliament to stop it.", FX(type="title", kicker="The pushback", text="'A prelude to privatisation'")),
   ("The Finance Minister introduced the Bill in the Lok Sabha, and it was sent straight to the Standing Committee on Finance.", "rs_chair"),
   ("Parliamentary Affairs Minister Kiren Rijiju told the Rajya Sabha the government will never do anything like bulldozing.", FX(type="quote", text="We are referring that to the standing committee and we will never do anything like bulldozing.", name="Kiren Rijiju", role="Parliamentary Affairs Minister • Rajya Sabha")),
   ("To understand why one number matters so much, go back more than half a century.", "ls_begins"),
 ]),
 ch("INDIA", "Across India", "The night of nineteen sixty-nine", "Act two. The night of nineteen sixty-nine.",
    "14 BANKS", "nationalised in 1969", ["Banks to the villages", "Six more in 1980", "Credit for farmers"], S_HIST, [
   ("On the nineteenth of July, nineteen sixty-nine, fourteen of India's biggest private banks became government banks overnight.", FX(type="number", value=14, label="banks nationalised in one night", sub="19 July 1969 • deposits over Rs 50 crore each", kicker="1969")),
   ("The aim, in the Reserve Bank's own record, was to serve the needs of development in line with national policy.", "rbi"),
   ("The Supreme Court struck down the first law, so Parliament passed a new one in nineteen seventy.", FX(type="timeline", title="How the government banks were born", items=[["1955", "State Bank of India"], ["1969", "14 banks"], ["1970", "New Act"], ["1980", "6 more banks"]], active=3)),
   ("A new law, the Banking Companies Acquisition and Transfer of Undertakings Act, made the takeover stick.", "ls_list1"),
   ("In nineteen eighty, six more banks followed.", FX(type="number", value=6, label="more banks nationalised", sub="15 April 1980", kicker="1980")),
   ("That is why, more than half a century later, the Bill before Parliament amends laws named after nineteen seventy and nineteen eighty.", "ls_house"),
   ("The mission was simple: take banking out of the cities and into the villages.", "bob_village"),
   ("Within months, a Lead Bank Scheme gave each district a bank responsible for meeting its credit needs.", FX(type="title", kicker="December 1969", text="A lead bank for every district")),
   ("Banks were asked to lend to farmers, small traders and the weaker sections, the so-called priority sector.", "bob_kisan"),
   ("Today India has more than one lakh sixty thousand bank branches.", FX(type="number", value=160501, label="bank branches in India", sub="PIB, 2024", kicker="Reach")),
   ("More than one lakh of them are in rural and semi-urban areas.", FX(type="ring", value=63, suffix="%", label="of branches are rural or semi-urban", sub="1,00,686 of 1,60,501", kicker="Villages")),
   ("Public sector banks still carry much of that load, opening branches in small towns where profits are thin.", "bob_branch"),
   ("At a single credit outreach camp in Andhra Pradesh, banks sanctioned loans to more than one lakh account holders, worth over three thousand two hundred crore rupees.", FX(type="number", value=3216, prefix="Rs ", suffix=" CR", label="loans sanctioned at one credit camp", sub="1.03 lakh accounts • Narasaraopeta, Andhra Pradesh", kicker="One camp")),
   ("At a meeting of all the public sector banks, the Finance Minister spoke about that role in her own words.", ("f_history", 3)),
 ]),
 film("New Delhi", "The banks that reach the farm", "Finance Minister Nirmala Sitharaman on what public sector banks are for.", "f_history", 0, 55.6,
      "In this official video, Finance Minister Nirmala Sitharaman says public sector banks have historically ensured the flow of credit to the priority sector and financial inclusion, that credit to farmers, small businesses and weaker sections remains a top priority, and that success should be judged by whether credit is timely, adequate and productive.",
      S_HIST, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • PSB Confluence 2026"}),
 ch("INDIA", "New Delhi", "From fourteen per cent to under two", "Act three. From fourteen per cent to under two.",
    "1.69%", "bad loans today", ["Peak in 2018", "27 banks became 12", "Record profits"], S_FIX, [
   ("Less than ten years ago, these same banks were in deep trouble.", "sk_table"),
   ("Big loans from the boom years had stopped paying back, and a Reserve Bank review in twenty fifteen made banks declare them as bad.", "rbi"),
   ("By March twenty eighteen, more than fourteen rupees of every hundred they had lent had gone bad.", FX(type="ring", value=14.58, dec=2, suffix="%", label="of loans gone bad", sub="public sector banks • March 2018 peak", kicker="The low point")),
   ("Their bad loans stood at nearly nine lakh crore rupees.", FX(type="number", value=8.96, dec=2, prefix="Rs ", suffix=" LAKH CR", label="bad loans of public sector banks", sub="March 2018", kicker="The hole")),
   ("The government put in fresh capital again and again, more than three lakh crore rupees in five years.", FX(type="number", value=3.19, dec=2, prefix="Rs ", suffix=" LAKH CR", label="fresh capital for public sector banks", sub="2014-15 to 2018-19", kicker="Rescue")),
   ("Then came the mergers, which turned many small, weak banks into a few large ones.", "dfs_board"),
   ("Twenty-seven public sector banks became twelve.", FX(type="versus", title="Public sector banks", left=["27", "2017"], right=["12", "2020"], note="Ten banks merged into four on 1 April 2020")),
   ("The turnaround since then has been sharp, and it shows in every number the Finance Ministry now publishes.", "psb_hall"),
   ("Their profits have now risen for five years in a row.", FX(type="number", value=5, label="years in a row of rising profits", sub="public sector banks • Finance Ministry", kicker="Turnaround")),
   ("In twenty twenty-five twenty-six, the public sector banks earned a record profit of one lakh ninety-eight thousand crore rupees.", FX(type="number", value=1.98, dec=2, prefix="Rs ", suffix=" LAKH CR", label="net profit of public sector banks", sub="2025-26 • a record", kicker="Profit")),
   ("In the first half of this financial year alone, they earned one lakh nine thousand five hundred and forty crore, up nearly seventeen per cent.", FX(type="number", value=109540, prefix="Rs ", suffix=" CR", label="profit in the first half of 2026-27", sub="up 16.9% • Finance Ministry", kicker="This year")),
   ("Their bad-loan ratio has fallen to one point six nine per cent.", FX(type="versus", title="Bad loans, public sector banks", left=["14.6%", "MARCH 2018"], right=["1.69%", "SEPT 2026"], note="Gross NPA ratio • 1.93% in March 2026")),
   ("Their combined business has crossed three hundred lakh crore rupees for the first time.", FX(type="number", value=301.6, dec=1, prefix="Rs ", suffix=" LAKH CR", label="total business of public sector banks", sub="deposits plus loans • 30 September 2026", kicker="Size")),
   ("Abroad, the Finance Minister told investors what a business paper had noticed.", ("f_health", 3)),
 ]),
 film("Toronto, Canada", "The healthiest in years", "Finance Minister Nirmala Sitharaman on the state of Indian banks.", "f_health", 0, 42,
      "In this official video, Finance Minister Nirmala Sitharaman says not a single Indian bank now has net bad loans above one per cent, that Indian banks are in their healthiest position, and that this came from years of government effort to reform them and bring professional management.",
      S_FIX, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • Toronto"}),
 ch("INDIA", "Mumbai and New Delhi", "Why open the door?", "Act four. Why open the door?",
    "SBI #43", "in the world", ["Big banks for big plans", "Foreigners already own a slice", "A committee's map"], S_WHY, [
   ("So if the banks are this healthy, why let in more foreign money?", FX(type="title", kicker="The question", text="Healthy banks. Why change?")),
   ("The government's answer is scale: India's economy is growing fast, and its biggest lenders are still small by world standards.", "psb_hall2"),
   ("The twelve public sector banks hold more than half of all the assets in Indian banking.", FX(type="ring", value=55, suffix="%", label="of banking assets with public sector banks", sub="12 banks", kicker="Weight")),
   ("Yet only one of them, the State Bank of India, makes the world's top hundred by assets, at number forty-three.", FX(type="number", value=43, prefix="#", label="SBI's rank among the world's banks", sub="S&P Global, top 100 by assets", kicker="World")),
   ("Roads, ports, factories and green power for a developed India by twenty forty-seven need long, large loans.", "outreach"),
   ("Every rupee a bank lends must be backed by capital, its own money that can absorb losses.", FX(type="versus", title="Capital adequacy, public sector banks", left=["11.5%", "REQUIRED"], right=["16.6%", "MARCH 2026"], note="Capital to risk-weighted assets")),
   ("Large loans need still more capital, and the banks raised more than fifty thousand crore rupees from markets last year.", FX(type="number", value=50551, prefix="Rs ", suffix=" CR", label="capital raised by public sector banks", sub="2025-26", kicker="Fuel")),
   ("Foreign investors already own a slice of these banks through the stock market, but the twenty per cent ceiling limits how far that can go.", FX(type="number", value=11.07, dec=2, suffix="%", label="foreign portfolio holding in SBI", sub="Bank of Baroda 10.3% • PNB 6.66% • Sept 2026", kicker="Already in")),
   ("In private banks, the foreign limit is already seventy-four per cent.", FX(type="versus", title="Foreign ceiling", left=["74%", "PRIVATE BANKS"], right=["49%", "PSBs, PROPOSED"], note="Public sector banks today: 20%")),
   ("The Budget for twenty twenty-six twenty-seven announced a High Level Committee on Banking for Viksit Bharat, chaired by former Central Vigilance Commissioner Suresh N Patel.", FX(type="title", kicker="The road map", text="Committee on Banking for Viksit Bharat")),
   ("The stated aim is better access to global capital and technology, while public ownership and control stay.", "rbi"),
   ("A bank that can sell more shares to foreign investors can raise money without asking the taxpayer for it.", "dfs_podium"),
   ("The Finance Minister has made the pitch to foreign investors herself.", ("f_interest", 3)),
 ]),
 film("Toronto, Canada", "An open invitation", "Finance Minister Nirmala Sitharaman on foreign interest in Indian banking.", "f_interest", 0, 29.1,
      "In this official video, Finance Minister Nirmala Sitharaman says a great deal of investment is happening in Indian banking, that the sector is inviting a lot of international interest, and that more foreign banks can come to GIFT City.",
      S_WHY, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • Toronto"}),
 ch("INDIA", "New Delhi", "Inside the boardroom", "Act five. Inside the boardroom.",
    "1 WOMAN", "on every board", ["Smaller boards", "Experts required", "Staff seats go"], S_BOARD, [
   ("Money is only half the Bill; the other half is about who sits at the table.", "sk_table2"),
   ("Every public sector bank would need at least one woman independent director.", FX(type="number", value=1, label="woman independent director on every board", sub="at least one • every public sector bank", kicker="Boards")),
   ("Boards would be smaller, with clear categories of directors, so that everyone knows who represents whom.", "fm_sk"),
   ("References to the old Companies Act of nineteen fifty-six would be replaced with the Companies Act of twenty thirteen.", "fm_sk2"),
   ("At SBI, that means a chairman, up to four managing directors, up to five independent directors and up to three elected by shareholders.", FX(type="title", kicker="SBI board, at most", text="1 chair • 4 MDs • 5 independent • 3 elected")),
   ("Government and Reserve Bank nominees would still sit on the board.", "sk_review"),
   ("Independent directors would need real expertise, in technology, fintech, risk, green finance or human resources.", FX(type="title", kicker="Who qualifies", text="Tech • Risk • Green finance • HR")),
   ("A managing director could serve up to five years at first, and up to ten in all.", FX(type="versus", title="Top job tenure", left=["5 YRS", "FIRST TERM"], right=["10 YRS", "MAXIMUM"], note="Non-executive chairman: 4 years, up to 8")),
   ("SBI's local boards, a structure from the nineteen fifties, would be abolished.", FX(type="title", kicker="SBI", text="Local boards abolished")),
   ("Managing directors would get longer, steadier terms, so that a bank's plans do not change with every new chief.", "dfs_podium"),
   ("And the seats reserved for a workman director and an officer director, chosen from the staff, would go.", "staff"),
   ("That last change is the one employees feel most strongly about.", "staff2"),
   ("The government's view is that boards need specialists to compete with private banks and fintech companies that move very fast.", "psb_panel"),
   ("Here is how the Finance Minister sees what these banks already have.", ("f_strengths", 3)),
 ]),
 film("New Delhi", "What few can copy", "Finance Minister Nirmala Sitharaman on the strengths of public sector banks.", "f_strengths", 0, 34,
      "In this official video, Finance Minister Nirmala Sitharaman says public sector banks have advantages few institutions can replicate: a vast customer base, a wide branch network, presence everywhere, long experience and growing digital capabilities, which should turn into stronger competitive positions.",
      S_BOARD, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • PSB Confluence 2026"}),
 ch("INDIA", "New Delhi", "The other side", "Act six. The other side.",
    "51%", "the promised floor", ["Privatisation fears", "Rural branches", "Staff voices"], S_OBJ, [
   ("Not everyone is convinced, and the Bill has drawn some of the sharpest exchanges of the session.", "ls_chair"),
   ("The Congress has said it will oppose the Bill as a prelude to privatisation.", FX(type="quote", text="A prelude to privatisation.", name="Congress", role="Opposition party • on the Bill")),
   ("Its MPs, including Karti Chidambaram and Saptagiri Ulaka, asked for the Bill to go to a committee.", "ls_house"),
   ("A union of bank officers says that only a year earlier, the government had said there was no such proposal.", FX(type="title", kicker="The unions ask", text="What stops the next step?")),
   ("Economists and former officials have also asked for the Bill to be withdrawn, or at least sent to the Standing Committee on Finance.", "ls_begins"),
   ("They argue that the promise of majority control could itself be changed by a later amendment.", "staff2"),
   ("They fear that investors chasing profit could push banks to shut small rural branches, and raise charges and minimum balances.", "bob_women"),
   ("They say removing the staff directors silences employees inside the boardroom, and have planned black badges and possibly a strike.", "staff"),
   ("The government's answer rests on three locks.", ("f_transform", 0)),
   ("First, the government keeps a majority, at least fifty-one per cent.", FX(type="ring", value=51, suffix="%", label="government's minimum stake", sub="lock one", kicker="Majority")),
   ("Second, foreign voting rights stay capped at ten per cent.", FX(type="number", value=10, suffix="%", label="cap on foreign voting rights", sub="lock two", kicker="Votes")),
   ("Third, the Reserve Bank must approve anyone taking five per cent or more.", FX(type="number", value=5, suffix="%", label="stake that needs RBI approval", sub="lock three", kicker="Approval")),
   ("And the forty-nine is a ceiling the Centre must notify, not an automatic number, so it could be set lower.", FX(type="title", kicker="Read carefully", text="Up to 49%, not automatic")),
   ("Both sides will now make their case before the standing committee, which can hear the Finance Ministry, the Reserve Bank and the banks.", "sk_review"),
 ]),
 ch("INDIA", "Your bank branch", "What it means for your money", "Act seven. What it means for your money.",
    "Rs 5 LAKH", "deposit insurance", ["Savings insured", "Branch stays", "Watch the committee"], S_YOU, [
   ("So what changes for you, the next time you walk into your bank?", "pnb_branch"),
   ("For now, nothing at all: this is a Bill, not a law, and your account, your loan and your branch run exactly as before.", FX(type="title", kicker="Right now", text="A Bill, not yet a law")),
   ("It must pass the committee, both Houses of Parliament, and get the President's assent.", FX(type="timeline", title="The road ahead", items=[["Bill", "introduced"], ["Committee", "hearings"], ["Lok Sabha", "vote"], ["Rajya Sabha", "vote"], ["President", "assent"]], active=2)),
   ("Your savings stay insured up to five lakh rupees per depositor in each bank, as they have been since twenty twenty.", FX(type="number", value=5, prefix="Rs ", suffix=" LAKH", label="deposit insurance per depositor, per bank", sub="DICGC • since 4 February 2020", kicker="Your savings")),
   ("The Reserve Bank still regulates every bank, whoever owns its shares, and sets the rules on interest, charges and safety.", "rbi"),
   ("Shareholders who own bank shares will watch for something else: whether foreign demand lifts these stocks.", "psb_hall"),
   ("If foreign capital does come, supporters say it could mean stronger banks, better technology and bigger loans for industry.", "psb_dais"),
   ("Employees will want to know whether they keep a voice on the board.", "staff"),
   ("Critics say the test will be whether the village branch and the farm loan survive the push for profit.", "bob_kisan2"),
   ("Farmers, small traders and self-help groups depend on these banks more than anyone.", "bob_women"),
   ("Watch three things: the committee's report, the ceiling the Centre actually notifies, and what happens to rural lending.", FX(type="title", kicker="What to watch", text="Report • Ceiling • Village lending")),
   ("Fifty-seven years after one night in nineteen sixty-nine, the question is no longer whether these banks survive, but who will help them grow.", FX(type="versus", title="Foreign ceiling, public sector banks", left=["20%", "TODAY"], right=["49%", "PROPOSED MAX"], note="Government stake: never below 51%")),
   ("The Finance Minister has set out where she wants them to go.", ("f_transform", 3)),
 ]),
 film("New Delhi", "The next phase", "Finance Minister Nirmala Sitharaman on what comes next for public sector banks.", "f_transform", 0, 37,
      "In this official video, Finance Minister Nirmala Sitharaman says public sector banks have shown they can transform, and the next phase should turn that strength into greater ambition, competitiveness and leadership, helping to finance a developed India.",
      S_YOU, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • PSB Confluence 2026"}),
]

if __name__ == "__main__":
    d = feature(6, "psb_banking_bill", "49 per cent: who will own India's government banks?", "VNN Special",
                "Twelve government banks hold more than half of India's banking business, and today foreign investors may own at most one-fifth of any of them. A Bill now before a parliamentary committee would let that rise to forty-nine per cent. In this VNN Special: what the Bill changes, why the government wants it and why its critics object, and what it means for your savings.",
                CH, MEDIA, youtube={
                    'title': "Banking Reforms Bill 2026 Explained: 49% FDI in PSU Banks, SBI – What Changes for You | VNN Special",
                    'hook': 'WHO WILL OWN YOUR BANK?', 'hook2': '20% TO 49% FOREIGN',
                    'first': "The Banking Corporate Governance Reforms Bill 2026 explained: why the government wants to raise the foreign investment limit in public sector banks like SBI, PNB and Bank of Baroda from 20% to 49%, the board changes, the privatisation objections, and what it means for your deposits.",
                    'tags': ['Banking Corporate Governance Reforms Bill 2026', 'banking reforms bill', 'PSU bank FDI 49%', 'public sector banks FDI', 'SBI FDI limit', 'bank privatisation India', 'Nirmala Sitharaman banking bill', 'PSU banks news', 'bank nationalisation 1969', 'PSB net profit record', 'NPA public sector banks', 'Winter Session 2026', 'deposit insurance 5 lakh', 'Kiren Rijiju standing committee', 'banking bill explained'],
                    'hashtags': ['#BankingReforms', '#PSUBanks', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (24 Dec 2026): PSU bank / banking reforms bill ≈ 3M – Apni Pathshala Winter Session bills 1.13M/2 d; UPSC Wallah 'Banking Reforms Bill Explained!' 668K/2 d; Ankit Avasthi Insights 'Big Banking Reform! PSU Banks, FDI Rules' 549K/1 d; Masth Magaa 265K/4 d; Clear Talks with Pinky 206K/6 d; Kumudam 164K/4 d; The Wire 142K/4 d; Current Affairs Funda 132K/6 d",
                })
    d["feature"].update(made="24 Dec 2026", facts_as_of="26 Dec 2026 (Bill introduced in the Lok Sabha 24 Dec 2026 and referred to the Standing Committee on Finance; provisions as reported from the Bill; PSB data H1 2026-27 of 18 Nov 2026)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "6_psb_banking_bill.json"), "w"), ensure_ascii=False, indent=1)
