"""VNN Special 11 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: "Your loan, your rights: India's borrowing squeeze" – the RBI's new loan-recovery conduct rules in force from
1 Jan 2027 (Commercial Banks – Responsible Business Conduct Fourth Amendment Directions, 2026, RBI/2026-27/223 of 6 Aug 2026;
matching directions for NBFCs and other lenders), told against the RBI Financial Stability Report of 30 Dec 2026 (household
debt 45.9% of GDP, consumption and gold loans, multiple live loans), the gold-loan squeeze after gold fell nearly 30% from
its January 2026 peak (PSB margin calls 53,406 and auction notices 12,111 in Apr–Sep 2026; Finance Minister's Lok Sabha
advice of 21 Dec to give borrowers time), and the surge in digital lending app complaints (8,936 on RBI's Sachet portal
Apr–Nov 2026; FM in Lok Sabha Question Hour 28 Dec: eight NBFC licences revoked, MeitY empowered body, RBI preparing a
whitelist). Objections stated fairly: lenders sought a six-month relief window from the RBI before auctions; opposition
leaders (Congress's Jairam Ramesh) said families were losing heirloom jewellery; the FSR itself calls household debt
manageable.

Slot 11 replaces Special 11 'plastic notes' (made 7 Dec 2026, off air since ~15 Dec, on YouTube https://youtu.be/R4K6afe0CpA).
Slots 1-6 are off air but NOT on YouTube yet, so they are not overwritten (same practice as 22-30 Dec).

Trend signal (2 Jan 2027, YouTube search, this week, sorted by views &sp=CAMSAggD): Sagar Sinha 'Loan Recovery के नियम बदल
गए 1 जनवरी 2027 से' 4.36M/4 d; DLS News '1 जनवरी 2027 से 10 नए नियम' 1.65M/5 d; NDTV India '1 January 2027 Rules' 1.48M/1 d
(outlet, not used); Cashless Master 818K; Vijay Sardana INSIGHTS 'घर-घर कर्ज का जाल? RBI की बड़ी चेतावनी!' 256K/20 h; Money9
'Household Debt 45.9%' 89K/1 d; Coffee With Sumeet Jain 'Loan Recovery Rules Changed from Jan 1' 90K/2 d; Mint 88K/20 h;
Business Standard 52K/1 d. Bigger but not chosen: Sheikh Hasina at the Benapole/Petrapole border (Bangladesh politics, live
streams 3–4M), US strikes on Cuba (BBC 5.7M, Dhruv Rathee 4.5M – no Indian official angle), Baawri trailer (film),
IND v SL T20Is (sport), Parliament banter shorts (party figures).

Voices / films: Nirmala Sitharaman Office (X) 2137440532477702466 (28 Dec 2026, Lok Sabha Question Hour on fraudulent digital
loan apps, Sansad TV feed, 290.6 s; contact sheet looked at, speech by faster-whisper – the Minister answers in Hindi): ld_fm_apps1
= 145–207 s (RBI action against NBFCs, licences revoked, MeitY), ld_fm_apps2 = 219–290 s (apps banned, RBI whitelist, mule and
rented accounts, shell companies, awareness to move from reactive to preventive), ld_lsq = 0–40 s b-roll of the question being
asked (no sound used). Sansad TV's own name straps are burnt in → no VNN strap on those films. Reused: bk_health (FM in Toronto,
banks' health; re-hosted for Specials 6/9). No owner clip of the FM's 21 Dec gold-loan answer or of the RBI Governor/Deputy
Governor on gold loans could be found from the cloud → their words as quote cards. Photos: RBI (X), Nirmala Sitharaman Office (X),
Ministry of Finance (X), Bank of Baroda and PNB (X) – as used in Special 9. No outlet clips, no stock."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
RBI = "Reserve Bank of India (X) • File photo"
NSO = "Nirmala Sitharaman Office (X) • File photo"
LS = "Nirmala Sitharaman Office (X) • File video • Lok Sabha, Sansad TV feed"
MEDIA = {
    # --- films ---
    "f_apps1": {"image": FILMS.format("ld_fm_apps1.mp4"), "credit": LS},
    "f_apps2": {"image": FILMS.format("ld_fm_apps2.mp4"), "credit": LS},
    "f_lsq": {"image": FILMS.format("ld_lsq.mp4"), "credit": LS + " • Question Hour"},
    "f_history": {"image": FILMS.format("bk_history.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_strengths": {"image": FILMS.format("bk_strengths.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_transform": {"image": FILMS.format("bk_transform.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_health": {"image": FILMS.format("bk_health.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • Toronto"},
    # --- RBI ---
    "rbi_gov": {"image": X.format("HZ5iGC-bwAAAZ18"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_slbc": {"image": X.format("HZ5iGC1agAAMNZP"), "credit": RBI + " • State Level Bankers' Committee"},
    "rbi_meet": {"image": X.format("HZvsCGNaQAAM1K4"), "credit": RBI + " • Meeting with bankers"},
    "rbi_sg": {"image": X.format("HZQJIE8bsAEffiE"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_card": {"image": X.format("HaRz5P2boAA6CBl"), "credit": RBI, "textimg": True},
    "rbi_dc": {"image": X.format("HVkpK1jboAAccVV"), "credit": RBI + " • RBI Data Centre, Bhubaneswar"},
    "rbi_dc2": {"image": X.format("HVkpK1taAAAkDL7"), "credit": RBI + " • RBI Data Centre, Bhubaneswar"},
    # --- Finance Ministry ---
    "psb_podium": {"image": X.format("HQAY24jbcAATGKQ"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_hall": {"image": X.format("HP51TUlbIAAkYx2"), "credit": NSO + " • PSB Confluence 2026"},
    "psb_panel": {"image": X.format("HQAY7aWbsAAifIE"), "credit": NSO + " • PSB Confluence 2026"},
    "sk_review": {"image": X.format("HZUokCPaIAAxsAz"), "credit": NSO + " • PSB review, Sikkim"},
    "fm_sk": {"image": X.format("HZWWASZbwAIvPKr"), "credit": "Ministry of Finance (X) • File photo • PSB review, Sikkim"},
    "outreach": {"image": X.format("HNa_L37acAAjaQc"), "credit": NSO + " • Credit outreach, Andhra Pradesh"},
    # --- banks' own pictures ---
    "bob_village": {"image": X.format("HZ5UhIUaEAAGG2F"), "credit": "Bank of Baroda (X) • File photo • Vadodara district"},
    "bob_branch": {"image": X.format("HZP8iv6bQAAP9dB"), "credit": "Bank of Baroda (X) • File photo • New branch, Odisha"},
    "bob_women": {"image": X.format("HZpP03LbcAEgSy1"), "credit": "Bank of Baroda (X) • File photo • Customer outreach"},
    "pnb_branch": {"image": X.format("HaN8cWOaUAA7IQ-"), "credit": "Punjab National Bank (X) • File photo • Amritsar"},
    "pnb_door": {"image": X.format("HY746-QaoAABvML"), "credit": "Punjab National Bank (X) • File photo"},
}

def FX(**k): return {"fx": k}

S_RULES = ("RBI (Commercial Banks – Responsible Business Conduct) Fourth Amendment Directions, 2026, RBI/2026-27/223, "
           "DOR.MCS.REC.No.193/01-01-032/2026-27 of 6 Aug 2026, effective 1 Jan 2027 (new Section L, paras 454A–454AB: contact only "
           "08:00–19:00; harsh practices barred incl. abuse, social-media shaming, anonymous/excessive calls, harassing relatives or "
           "co-workers, false statements; IIBF-certified agents; agency list on the bank website updated within 7 days; agency details "
           "at least one day before the first visit; ID card + authorisation letter; calls recorded, kept 6 months; grievance officer "
           "named in every recovery notice) ; Business Today 6 Aug 2026 (same; banks' targets must not encourage harsh practices) ; "
           "https://taxguru.in/rbi/rbi-issues-comprehensive-commercial-bank-recovery-agent-loan-recovery-conduct-directions-january-2027.html ; "
           "https://www.businesstoday.in/personal-finance/banking/story/rbi-tightens-loan-recovery-rules-bars-harassment-and-strengthens-borrower-protection-547762-2026-08-06 ; "
           "https://www.lawbull.in/guides/rbi-loan-recovery-agent-rules-2027/")
S_DEBT = ("RBI Financial Stability Report, 30 Dec 2026 (household debt 45.9% of GDP end-March 2026, 45.5% end-Sep 2025; non-housing "
          "~58% of household borrowing; a little over three-fourths of non-housing retail loans for consumption, 41.2% of those "
          "unsecured; over 72% of borrowers with unsecured consumption loans under Rs 50,000 have 3+ live loans; 86% of bank personal "
          "loans to borrowers earning up to Rs 15 lakh; 'household debt in India remains manageable and borrower quality is broadly "
          "sound') ; The Pioneer 31 Dec 2026 (net financial savings 6.3% of GDP in 2025-26 vs 7.1%; net new borrowing 6.2% vs 4.9%) ; "
          "https://www.angelone.in/news/economy/rbi-report-gold-loans-share-rises-to-23-2-as-household-debt-hits-45-9-of-gdp ; "
          "https://ipanewspack.com/household-debt-rises-to-46-needs-tighter-vigilance-rbi-report/ ; "
          "Bank loans +20.3% vs deposits +16.8% in the year to 30 Nov 2026 (RBI data, as used in Special 9; Business Today 22 Dec 2026) ; "
          "https://dailypioneer.com/business/household-debt-rises-to-459-of-gdp-as-net-financial-savings-fall-rbi-flags-pockets-of-stress ; "
          "https://www.studyiq.com/articles/rbi-financial-stability-report-december-2026/")
S_GOLD = ("RBI FSR 30 Dec 2026 (gold loans +51.3% y-o-y to Sep 2026; share of non-housing retail loans 14.9% Mar 2024 → 23.2% Sep 2026) ; "
          "Moneylife 7 Dec 2026 (gold fell over 30% from a record near Rs 1.8 lakh per 10 g to ~Rs 1.2 lakh end-Nov; LTV caps 85/80/75%; "
          "FM: 'banks will have to give that little space for them to come back and redeem their loans'; Deputy Governor Swaminathan J: "
          "auction a last resort; Governor: no system-level stress; gold loan book Rs 23.3 lakh crore Sep 2026 per CRIF High Mark) ; "
          "Business Today 5 Dec 2026 (FM: banks need to give space to borrowers) ; Business Today 22 Dec 2026 (gold down nearly 30% from "
          "its January 2026 peak; worked example Rs 2 lakh gold, Rs 1.70 lakh loan → Rs 60,000 more gold or Rs 51,000 repayment) ; "
          "Moneylife 21 Dec 2026 (MoS Finance Pankaj Chaudhary, written reply, Lok Sabha: PSB margin calls 53,406 and auction notices "
          "12,111 in Apr–Sep 2026 vs 21,083 margin calls in all of 2025-26; Tamil Nadu 16,799; RBI safeguards: notice, reserve price at "
          "least 90% of value, two newspapers, surplus back in 7 working days, gold released within 7 working days of repayment or "
          "Rs 5,000 a day) ; Deccan Chronicle (~50,000 margin calls by nationalised banks, Tamil Nadu tops) ; Greater Kashmir / Business "
          "Upturn 21-22 Dec 2026 (FM in Lok Sabha Question Hour: 'this is very clearly a sensitive issue') ; "
          "https://www.moneylife.in/article/finance-minister-sitharaman-asks-banks-to-give-gold-loan-borrowers-time-before-auctions/82381.html ; "
          "https://www.moneylife.in/article/gold-loan-recovery-margin-calls-surge-to-53406-in-6-months-psbs-issue-12111-auction-notices-says-govt/82523.html ; "
          "https://www.deccanchronicle.com/fall-in-gold-prices-trigger-50k-margin-calls-by-nationalised-banks-tamil-nadu-tops-the-list ; "
          "https://www.businesstoday.in/personal-finance/story/took-a-gold-loan-at-peak-prices-heres-how-much-additional-collateral-you-may-need-now-574902-2026-12-22 ; "
          "https://www.businesstoday.in/latest/corporate/story/fm-says-banks-need-to-give-space-to-borrowers-to-repay-gold-loans-571449-2026-12-05 ; "
          "https://www.greaterkashmir.com/business/fm-asks-banks-to-give-reasonable-time-to-gold-loan-borrowers-avoid-rushed-auctions-12935190")
S_APPS = ("Lok Sabha Question Hour 28 Dec 2026, Q.83 on fraudulent digital loan apps (asked by Anurag Singh Thakur): FM Nirmala Sitharaman – "
          "RBI Sachet portal 8,936 complaints Apr–Nov 2026 vs 3,965 in 2024-25; 'The numbers are growing'; RBI revoked licences of eight "
          "NBFCs for violations and fraud by outsourced entities; MeitY empowered body; RBI preparing a whitelist; Be Aware booklets in 13 "
          "languages ; Nirmala Sitharaman Office (X) post of 28 Dec 2026 with the video ; RBI recovery directions 2026 (device restrictions "
          "only on devices the loan financed, none before 30 days past due, outgoing calls not before 60 days, incoming calls/SMS/SOS always "
          "on, lifted within one hour of payment, Rs 250 an hour compensation; contacts, photos, call logs, location may not be accessed) ; "
          "https://newsonair.gov.in/govt-says-over-15900-complaints-received-against-digital-lending-apps-since-2024-up-to-november-this-year/ ; "
          "https://menafn.com/1112171302/Complaints-Against-Digital-Lending-Apps-Surge-To-8936-In-FY27-So-Far-Govt-Taking-Action-FM-Sitharaman ; "
          "https://www.theweek.in/wire-updates/business/2026/12/28/rbi-s-sachet-portal-gets-8-936-complaints-between-april-nov-against-digital-lending-apps-sitharaman.html ; "
          "https://x.com/nsitharamanoffc/status/2137440532477702466")
S_BANKS = ("RBI Financial Stability Report 30 Dec 2026 (banks' gross NPA 1.6% Sep 2026, a multi-decadal low; CRAR 17.6%; LCR 132.2%; "
           "stress test of 46 banks to March 2028: GNPA up to 3.8% in the severe scenario, no bank below the 5.5% CET1 minimum; "
           "'household debt in India remains manageable') ; All India Radio News 30 Dec 2026 (system resilient, banks well capitalised) ; "
           "https://www.studyiq.com/articles/rbi-financial-stability-report-december-2026/ ; "
           "https://newsonair.gov.in/rbi-says-indian-financial-system-remains-resilient-amid-global-uncertainties/ ; "
           "https://ipanewspack.com/household-debt-rises-to-46-needs-tighter-vigilance-rbi-report/")
S_RIGHTS = ("RBI recovery directions 2026 (grievance officer's name, email, phone and address in every recovery notice; compensation for "
            "losses from non-compliant recovery; matching directions for NBFCs RBI/2026-27/230 and for other lenders; unregulated "
            "money-lenders outside) ; complaint path: bank first, then after 30 days the RBI Integrated Ombudsman at cms.rbi.org.in or "
            "14448, free; police 112 for threats ; Sachet portal for unregulated lenders ; "
            "https://www.lawbull.in/guides/rbi-loan-recovery-agent-rules-2027/ ; "
            "https://taxguru.in/rbi/rbi-issues-comprehensive-commercial-bank-recovery-agent-loan-recovery-conduct-directions-january-2027.html ; "
            "https://newsonair.gov.in/govt-says-over-15900-complaints-received-against-digital-lending-apps-since-2024-up-to-november-this-year/")
S_YOU = ("Objections: lenders sought a six-month reprieve from the RBI before auctions (Moneylife 7 Dec 2026; Khaleej Times/Reuters) ; "
         "Congress leader Jairam Ramesh on gold-loan auctions (Deccan Herald) ; RBI FSR 30 Dec 2026 (mule-account debit holds from "
         "1 Jul 2027; stress tests yearly from 2027) ; Union Budget 1 Feb 2027 ; "
         "https://www.khaleejtimes.com/indian-lenders-seek-rbi-relief-as-gold-price-slump-strains-borrowers-sources-say ; "
         "https://www.deccanherald.com/india/pms-nari-vandan-is-at-its-peak-jairam-ramesh-swipe-at-modi-over-gold-loan-auctions-4244085 ; "
         "https://www.moneylife.in/article/finance-minister-sitharaman-asks-banks-to-give-gold-loan-borrowers-time-before-auctions/82381.html ; "
         "https://www.studyiq.com/articles/rbi-financial-stability-report-december-2026/")

CH = [
 ch("INDIA", "Across India", "The call at ten at night", "Act one. The call at ten at night.",
    "8 AM – 7 PM", "the only hours agents may call", ["Calls 8 am to 7 pm", "No threats, no shaming", "Calls recorded"], S_RULES, [
   ("Picture a phone ringing at ten at night, and a stranger on the line demanding money you owe a bank.", "pnb_door"),
   ("He threatens to tell your neighbours, your office, even your relatives.", "bob_women"),
   ("For years, millions of Indian borrowers have known that call, and their complaints have reached Parliament.", ("f_lsq", 8)),
   ("Now, that call breaks the Reserve Bank's rules.", "rbi_card"),
   ("Recovery agents for banks may contact you only between eight in the morning and seven in the evening, unless you ask otherwise.", FX(type="number", value=11, label="hours a day when agents may call", sub="8 am to 7 pm • RBI directions", kicker="The window")),
   ("They must stay away during a death in the family, a medical emergency or a wedding.", FX(type="title", kicker="Off limits", text="Grief, illness, weddings")),
   ("Abuse, threats, anonymous calls, and posting your details on social media are all banned.", FX(type="title", kicker="Banned", text="No threats, no shaming")),
   ("So is harassing your relatives, your friends or the people you work with.", "outreach"),
   ("Every agent must be trained and certified by the Indian Institute of Banking and Finance.", "psb_hall"),
   ("Your bank must tell you who the agency is at least one day before the first visit, and list every agency on its website.", FX(type="number", value=1, label="day's notice before an agent's first visit", sub="agency list on the bank's website • RBI", kicker="Notice")),
   ("Recovery calls must be recorded, and the recordings kept for six months.", FX(type="number", value=6, label="months: how long call recordings are kept", sub="longer if the case is in court • RBI", kicker="On record")),
   ("The rules took effect on the first of January twenty twenty-seven, after the Reserve Bank issued them in August.", FX(type="timeline", title="The new rule book", items=[["6 Aug 2026", "Issued"], ["1 Jan 2027", "In force"]], active=2)),
   ("But why did the regulator need to write them so firmly, now?", FX(type="title", kicker="The question", text="Why now?")),
   ("Because Indian families are borrowing more than ever before.", "rbi_gov"),
 ]),
 ch("INDIA", "Mumbai", "Forty-six rupees of every hundred", "Act two. Forty-six rupees of every hundred.",
    "45.9%", "household debt to GDP", ["Debt at record", "Savings falling", "Three or more loans"], S_DEBT, [
   ("Every six months, the Reserve Bank publishes a health check of India's money system, the Financial Stability Report.", "rbi_sg"),
   ("The latest one, released just before the new year, carries one number that stands out.", "rbi_card"),
   ("Indian households now owe an amount equal to forty-five point nine per cent of the country's GDP.", FX(type="number", value=45.9, dec=1, suffix="%", label="household debt as a share of GDP", sub="end-March 2026 • RBI Financial Stability Report", kicker="The number")),
   ("Six months earlier, it was forty-five point five.", FX(type="versus", title="Household debt, per cent of GDP", left=["45.5", "SEP 2025"], right=["45.9", "MAR 2026"], note="RBI Financial Stability Report")),
   ("At the same time, the money families save, after paying off what they borrow, has shrunk.", "bob_branch"),
   ("Net financial savings fell from seven point one per cent of GDP to six point three.", FX(type="versus", title="Net financial savings, per cent of GDP", left=["7.1", "2024-25"], right=["6.3", "2025-26"], note="Preliminary • RBI data")),
   ("About fifty-eight per cent of household debt is now for things other than a home.", FX(type="ring", value=58, suffix="%", label="of household debt is not for a home", sub="RBI Financial Stability Report")),
   ("Most of it pays for what we consume: phones, holidays, weddings, school fees.", "bob_women"),
   ("And many borrowers are juggling several loans at once.", "pnb_branch"),
   ("Banks have been lending fast: in the year to November, their loans grew by more than twenty per cent.", ("f_history", 12)),
   ("More than seventy-two per cent of people with a small unsecured loan, under fifty thousand rupees, have at least three loans running.", FX(type="ring", value=72, suffix="%", label="of small-loan borrowers have 3 or more loans", sub="unsecured loans under Rs 50,000 • RBI", kicker="Juggling")),
   ("Eighty-six per cent of personal loans from banks go to people earning up to fifteen lakh rupees a year.", FX(type="number", value=86, suffix="%", label="of bank personal loans go to incomes up to Rs 15 lakh", sub="RBI Financial Stability Report", kicker="Who borrows")),
   ("The Reserve Bank's verdict is calm: it says household debt remains manageable, and borrower quality broadly sound.", FX(type="quote", text="Household debt in India remains manageable and borrower quality is broadly sound.", name="Reserve Bank of India", role="Financial Stability Report • December 2026")),
   ("But one kind of loan has grown faster than all the rest, and it sits in almost every Indian home.", "bob_village"),
 ]),
 ch("INDIA", "Chennai, Hyderabad and across India", "When gold lost its shine", "Act three. When gold lost its shine.",
    "53,406", "gold-loan margin calls in 6 months", ["Gold loans boomed", "Gold price fell", "Banks told: give time"], S_GOLD, [
   ("For generations, gold has been the Indian family's emergency fund.", "bob_women"),
   ("When gold prices soared, millions pledged their jewellery for bigger loans.", "bob_branch"),
   ("Gold loans grew fifty-one point three per cent in a year.", FX(type="number", value=51.3, dec=1, suffix="%", label="growth in gold loans in a year", sub="to September 2026 • RBI", kicker="The boom")),
   ("Their share of retail loans outside housing went from fourteen point nine to twenty-three point two per cent.", FX(type="versus", title="Gold loans, share of non-housing retail loans", left=["14.9%", "MAR 2024"], right=["23.2%", "SEP 2026"], note="RBI Financial Stability Report")),
   ("Then gold fell, by nearly thirty per cent from its peak in January twenty twenty-six.", FX(type="number", value=30, suffix="%", label="fall in gold from its January 2026 peak, nearly", sub="about Rs 1.8 lakh to Rs 1.2 lakh per 10 g", kicker="The fall")),
   ("Take a family that pledged gold worth two lakh rupees and borrowed one lakh seventy thousand.", FX(type="versus", title="The pledge, in rupees", left=["2L", "GOLD"], right=["1.7L", "LOAN"], note="85% loan-to-value • illustration")),
   ("After the fall, that gold is worth about one lakh forty thousand, less than the loan.", FX(type="number", value=1.4, dec=1, prefix="Rs ", suffix=" LAKH", label="value of the same gold after the fall", sub="illustration • gold down 30%", kicker="Underwater")),
   ("To stay within the rules, the bank asks for sixty thousand rupees more in gold, or about fifty-one thousand rupees in cash.", FX(type="versus", title="To restore the loan, Rs", left=["60,000", "MORE GOLD"], right=["51,000", "OR CASH"], note="illustration")),
   ("That demand is called a margin call.", FX(type="title", kicker="The word", text="Margin call")),
   ("In just six months, public sector banks sent fifty-three thousand four hundred and six of them.", FX(type="versus", title="PSB gold-loan margin calls", left=["21,083", "ALL 2025-26"], right=["53,406", "APR-SEP 2026"], note="Lok Sabha reply • Ministry of Finance")),
   ("They also issued twelve thousand one hundred and eleven auction notices, with Tamil Nadu at the top of the list.", FX(type="number", value=12111, label="gold auction notices by public sector banks", sub="April to September 2026 • Lok Sabha reply", kicker="Auction")),
   ("The Finance Minister told banks that if people came to them, it was because they really needed the money, and they must give borrowers a little space to redeem their loans.", ("f_strengths", 10)),
   ("In the Lok Sabha, she called it very clearly a sensitive issue, and the Reserve Bank has told lenders to treat an auction as the last resort.", FX(type="quote", text="This is very clearly a sensitive issue.", name="Nirmala Sitharaman", role="Union Finance Minister • Lok Sabha")),
   ("If your gold is ever auctioned, the reserve price must be at least ninety per cent of its value, and any surplus comes back to you within seven working days.", FX(type="number", value=90, suffix="%", label="minimum reserve price at a gold auction", sub="of the gold's current value • surplus back in 7 working days", kicker="Your protection")),
 ]),
 ch("INDIA", "Lok Sabha, New Delhi", "The app that knew your contacts", "Act four. The app that knew your contacts.",
    "8,936", "complaints against loan apps in 8 months", ["Loan app complaints up", "8 licences revoked", "RBI whitelist coming"], S_APPS, [
   ("Not every lender sits behind a bank counter.", "rbi_dc"),
   ("Some live inside a phone: an app that lends in minutes, asks for access to your contacts, and then uses them.", "rbi_dc2"),
   ("In the Lok Sabha, a member asked the government what it was doing about fraudulent loan apps and the borrowers they exploit.", ("f_lsq", 2)),
   ("The Finance Minister's answer began with a number.", ("f_lsq", 20)),
   ("Between April and November, the Reserve Bank's Sachet portal received eight thousand nine hundred and thirty-six complaints against digital lending apps.", FX(type="number", value=8936, label="complaints against digital lending apps", sub="April to November 2026 • RBI Sachet portal", kicker="The complaints")),
   ("In the whole of twenty twenty-four twenty-five, there were three thousand nine hundred and sixty-five.", FX(type="versus", title="Complaints on the Sachet portal", left=["3,965", "2024-25"], right=["8,936", "APR-NOV 2026"], note="Lok Sabha • Ministry of Finance")),
   ("The numbers are growing, she said.", FX(type="quote", text="The numbers are growing.", name="Nirmala Sitharaman", role="Union Finance Minister • Lok Sabha")),
   ("She told the House that the Reserve Bank had revoked the licences of eight finance companies, over fraud by the agents they hired.", FX(type="number", value=8, label="finance companies lost their licences", sub="fraud by outsourced agents • RBI", kicker="Action")),
   ("The IT Ministry has set up an empowered body on unauthorised lending apps, and the Reserve Bank is preparing a whitelist of genuine ones.", FX(type="title", kicker="Coming", text="A whitelist of real lenders")),
   ("The new recovery rules also close a loophole on your phone.", "rbi_sg"),
   ("A lender may restrict a phone only if the loan paid for that phone, and not before thirty days of non-payment.", FX(type="timeline", title="If a loan paid for your phone", items=[["Day 30", "Limits may start"], ["Day 60", "Outgoing calls"], ["Always", "Incoming and SOS on"]], active=1)),
   ("Once you pay, the lock must go within an hour, or the lender pays you two hundred and fifty rupees for every hour of delay.", FX(type="number", value=250, prefix="Rs ", label="for every hour a wrongful lock stays on", sub="capped at the loan amount • RBI", kicker="Compensation")),
   ("And no lender may touch your contacts, photos, call logs or location to recover a loan.", FX(type="title", kicker="Hands off", text="Your contacts are yours")),
   ("Here is the Finance Minister in the Lok Sabha, in her own words.", ("f_apps1", 3)),
 ]),
 film("Lok Sabha, New Delhi", "Action is being taken", "Finance Minister Nirmala Sitharaman on fraudulent loan apps.", "f_apps1", 0, 62,
      "In this official video, Finance Minister Nirmala Sitharaman tells the Lok Sabha that action is being taken and more needs to be done, that the government and the IT Ministry are working with the Reserve Bank, and that the Reserve Bank has acted against finance companies whose outsourced agents committed fraud, revoking their licences.",
      S_APPS, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "Mumbai", "Strong banks, stretched homes", "Act five. Strong banks, stretched homes.",
    "1.6%", "bad loans of banks, lowest in decades", ["Banks healthy", "Stress test passed", "Families stretched"], S_BANKS, [
   ("So is this a banking crisis?", FX(type="title", kicker="The question", text="A crisis?")),
   ("The Reserve Bank's answer is no.", "rbi_gov"),
   ("Indian banks have rarely been this healthy.", "psb_podium"),
   ("Their gross bad loans are just one point six per cent of all loans, the lowest in decades.", FX(type="number", value=1.6, dec=1, suffix="%", label="gross bad loans of banks", sub="September 2026 • RBI Financial Stability Report", kicker="Bad loans")),
   ("Their capital is seventeen point six per cent of their risk-weighted loans, well above the rule book.", FX(type="number", value=17.6, dec=1, suffix="%", label="capital adequacy of banks", sub="September 2026 • RBI", kicker="Capital")),
   ("And they hold enough easy-to-sell assets to cover a month of heavy withdrawals, one point three times over.", FX(type="number", value=132.2, dec=1, suffix="%", label="liquidity coverage ratio of banks", sub="September 2026 • minimum 100% • RBI", kicker="Buffer")),
   ("The Reserve Bank also ran a stress test on forty-six banks, imagining a severe shock up to March twenty twenty-eight.", "rbi_meet"),
   ("Even then, bad loans would rise to about three point eight per cent, and no bank would fall below the core capital minimum.", FX(type="bars", title="Bad loans by March 2028, per cent", unit="%", rows=[["Baseline", 1.6, 1.6], ["Severe stress", 1.6, 3.8]], note="RBI stress test of 46 banks")),
   ("The strain is not in the banks.", FX(type="title", kicker="The real strain", text="In the family budget")),
   ("Even gold loans, the Reserve Bank says, are not a big risk to the system, at seven point seven per cent of all bank and finance-company credit.", FX(type="number", value=7.7, dec=1, suffix="%", label="of bank and NBFC credit is gold loans", sub="not a systemic risk, says the RBI", kicker="Gold loans")),
   ("It is in the household budget, where one more EMI can tip the balance.", "bob_women"),
   ("That is why the Reserve Bank is watching small, unsecured loans so closely.", "rbi_slbc"),
   ("And that is why the way a loan is recovered matters as much as the loan itself.", "rbi_card"),
   ("The Finance Minister has spoken about how far Indian banks have come.", ("f_health", 3)),
 ]),
 film("Toronto, Canada", "The healthiest in years", "Finance Minister Nirmala Sitharaman on the state of Indian banks.", "f_health", 0, 42,
      "In this official video, Finance Minister Nirmala Sitharaman says not a single Indian bank now has net bad loans above one per cent, that Indian banks are in their healthiest position, and that this came from years of government effort to reform them and bring professional management.",
      S_BANKS, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • Toronto"}),
 ch("INDIA", "Your phone, your door", "Your rights, step by step", "Act six. Your rights, step by step.",
    "14448", "RBI Ombudsman helpline, free", ["Ask for ID", "Complain to the bank", "Then the RBI Ombudsman"], S_RIGHTS, [
   ("So what do you do when the agent turns up?", FX(type="title", kicker="Your move", text="When the agent knocks")),
   ("First, ask for his identity card and the bank's authorisation letter, and check the agency's name on the bank's website.", "pnb_branch"),
   ("Second, remember that you choose the place where you are contacted.", "bob_branch"),
   ("Third, every recovery notice must carry the name, phone number and email of the bank's grievance officer.", "outreach"),
   ("If the agent crosses a line, complain to the bank in writing.", "pnb_door"),
   ("If the bank does not reply within thirty days, or you are not satisfied, go to the Reserve Bank Ombudsman.", FX(type="number", value=30, label="days to wait for the bank before going to the Ombudsman", sub="RBI Integrated Ombudsman Scheme", kicker="Step two")),
   ("You can complain online at cms dot rbi dot org dot in, or call one four four four eight, and it costs nothing.", FX(type="title", kicker="Free", text="cms.rbi.org.in • 14448")),
   ("If the rules were broken, the bank must compensate you for the loss.", "rbi_sg"),
   ("If anyone threatens violence, call the police on one one two.", FX(type="title", kicker="Emergency", text="Police: 112")),
   ("Keep every notice, message and call log, because that is your evidence.", "bob_women"),
   ("Finance companies and other regulated lenders have their own, matching rules.", "psb_panel"),
   ("Complaints about unregulated apps and lenders go to the Reserve Bank's Sachet portal.", "rbi_dc"),
   ("But the rules protect your dignity, not your dues: the money you borrowed still has to be repaid.", FX(type="title", kicker="Remember", text="Dignity, not a waiver")),
   ("The Finance Minister made a wider point in the House: action alone is not enough.", ("f_apps2", 4)),
 ]),
 film("Lok Sabha, New Delhi", "From reactive to preventive", "Finance Minister Nirmala Sitharaman on what more needs to be done.", "f_apps2", 0, 71,
      "In this official video, Finance Minister Nirmala Sitharaman tells the Lok Sabha that illegal loan apps have been banned, that the Reserve Bank is preparing a whitelist, that mule and rented accounts and shell companies are being shut down, and that with technology moving so fast, awareness is needed so that action moves from a reactive to a preventive mode.",
      S_APPS, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "Your home", "What it means for you", "Act seven. What it means for you.",
    "7 PM", "the new line for a recovery call", ["Borrow what you can repay", "Know your rights", "What to watch"], S_YOU, [
   ("Not everyone thinks the new order goes far enough, or in the right direction.", FX(type="title", kicker="The other side", text="Two objections")),
   ("Lenders asked the Reserve Bank for six months of breathing space before gold loans hit auction, and no such relief has been announced.", "rbi_meet"),
   ("Opposition leaders, among them the Congress's Jairam Ramesh, said families, many of them women, were losing heirloom jewellery.", "bob_women"),
   ("The government's answer: the rules already demand notice, a fair reserve price and the surplus back, and banks have been told to give time.", ("f_transform", 8)),
   ("For you, the lesson is simple.", FX(type="title", kicker="For you", text="Borrow what you can repay")),
   ("Before a new loan, add up every EMI you already pay.", "pnb_branch"),
   ("If you have a gold loan, watch the gold price, and talk to your bank before a margin call becomes an auction.", "bob_branch"),
   ("Borrow only from lenders regulated by the Reserve Bank, and never give an app your contact list.", "rbi_dc2"),
   ("If an app offers you money in minutes without asking a single question, ask yourself why.", "rbi_dc"),
   ("And if you are struggling to pay, speak to your bank early: it is far easier to change a repayment plan than to stop an auction.", "psb_hall"),
   ("Here is what to watch next.", FX(type="timeline", title="What to watch", items=[["Now", "RBI app whitelist"], ["1 Feb", "Union Budget"], ["Feb", "RBI policy"], ["1 Jul", "Mule-account holds"]], active=1)),
   ("Forty-six rupees of debt for every hundred of GDP is not a crisis, but it is a warning.", FX(type="number", value=45.9, dec=1, suffix="%", label="household debt to GDP", sub="manageable, says the RBI • worth watching", kicker="The warning")),
   ("And that call at ten at night?", "pnb_door"),
   ("It now breaks the Reserve Bank's rules, and you can report it.", FX(type="versus", title="When an agent may call", left=["ANY", "BEFORE"], right=["8-7", "NOW"], note="RBI recovery directions • in force 1 January 2027")),
 ]),
]

if __name__ == "__main__":
    d = feature(11, "loan_rights", "Your loan, your rights: India's borrowing squeeze", "VNN Special",
                "A recovery agent who calls you after seven in the evening is now breaking the Reserve Bank's rules. And it comes as Indian families owe more than ever: household debt equal to forty-five point nine per cent of the country's GDP. In this VNN Special: the new rules that protect borrowers, why gold loans and loan apps are hurting families, and what you can do if an agent crosses the line.",
                CH, MEDIA, youtube={
                    'title': "RBI Loan Recovery Rules 2027 Explained: No Calls After 7 PM, Gold Loan Margin Calls, Household Debt 45.9% | VNN Special",
                    'hook': 'NO CALLS AFTER 7 PM', 'hook2': 'YOUR LOAN, YOUR RIGHTS',
                    'first': "RBI's new loan recovery rules from 1 January 2027: agents may call only 8 am to 7 pm, no threats or social-media shaming, IIBF-certified agents, one day's notice, recorded calls, Rs 250 an hour for wrongful phone locks. Plus RBI's Financial Stability Report (household debt 45.9% of GDP), gold loan margin calls and auctions, loan app complaints, and how to complain to the RBI Ombudsman.",
                    'tags': ['RBI loan recovery rules', 'recovery agent rules 2027', 'loan recovery new rules 1 January 2027', 'RBI recovery agent guidelines', 'household debt India', 'RBI Financial Stability Report December 2026', 'gold loan margin call', 'gold loan auction', 'loan app harassment', 'Sachet portal', 'RBI Ombudsman complaint', 'Nirmala Sitharaman Lok Sabha', 'borrower rights India', 'digital lending apps'],
                    'hashtags': ['#LoanRecovery', '#RBI', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'RBI & your money',
                    'trend_signal': "YouTube search, this week, by views (2 Jan 2027): Sagar Sinha 'Loan Recovery rules changed from 1 January 2027' 4.36M/4 d; DLS News '10 new rules from 1 January 2027' 1.65M/5 d; Cashless Master 818K/4 d; Vijay Sardana INSIGHTS 'household debt trap? RBI's big warning' 256K/20 h; Money9 'Household Debt 45.9%' 89K/1 d; Coffee With Sumeet Jain 90K/2 d; Mint 88K/20 h; Business Standard 52K/1 d",
                })
    d["feature"].update(made="2 Jan 2027", facts_as_of="2 Jan 2027 (RBI recovery directions in force 1 Jan 2027; RBI FSR 30 Dec 2026; FM Lok Sabha 21 and 28 Dec 2026; PSB gold-loan data Apr-Sep 2026)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "11_loan_rights.json"), "w"), ensure_ascii=False, indent=1)
