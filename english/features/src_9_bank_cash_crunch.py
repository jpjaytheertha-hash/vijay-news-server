"""VNN Special 9 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: "Where did the money go? India's bank cash crunch" – the December 2026 liquidity squeeze in Indian banks, told
from the official record (RBI policy statement of 4 Dec 2026, RBI press releases on the variable rate repo auctions,
RBI's money-market data as reported, RBI Report on Trend and Progress of Banking 2025-26 of 28 Dec 2026): system liquidity
went from a surplus of about Rs 11 lakh crore (Aug-Sep 2026, after the 8 June FCNR(B)/foreign-borrowing swap window) to a
deficit of Rs 3.4 lakh crore on 21 Dec (largest since March 2010) and a net RBI injection of about Rs 3.84 lakh crore on
23 Dec; causes = ~Rs 2 lakh crore advance tax on 15-16 Dec, GST outflows from 20 Dec, slow government spending (cash
balances ~Rs 6 trillion per the Governor), festive cash (CIC +Rs 58,153 cr Oct, +Rs 72,314 cr Nov), RBI dollar sales,
credit growth 20.3% vs deposits 16.8% (to 30 Nov); RBI tightening (repo 5.25 → 5.50 on 7 Oct → 6.00 on 4 Dec; CPI 6.1% Oct;
55 reverse repos + OMO sales; daily CRR 99% from 16 Oct, back to 90% from 1 Dec) and then injections (14-day VRR 16 Dec
Rs 2 lakh crore notified, Rs 1,83,708 crore allotted; overnight VRRs; 14-day VRR Rs 1.5 lakh crore on 30 Dec, reversal 13 Jan
2027); bank health (GNPA 1.52%, CRAR 17.63%, LCR 132.20% – Sep 2026); deposit insurance Rs 5 lakh; FD rate rises (SBI 15 Dec,
HDFC Bank 16 Dec); EMI maths at +75 bps. Objections/other views stated fairly: Steve Hanke (Johns Hopkins) blames RBI
mismanagement; India Ratings and many analysts want durable liquidity via OMO purchases; SBI's Soumya Kanti Ghosh and
ISB's Prasanna Tantri see a temporary, tax-driven squeeze.

Slot 9 replaces Special 9 'BrahMos exports' (made 6 Dec 2026, off air since ~14 Dec, on YouTube https://youtu.be/dCKDVo_MP-s).
Slots 1-4 are off air but NOT on YouTube yet, so they are not overwritten (same practice as 22-28 Dec).

Trend signal (30 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): bank cash crunch ≈ 4.7M – Nayi Parakh
Clips 'Cash Crunch in Indian Banks: How Much Will It Impact the Economy?' 1.21M/4 d; StudyIQ IAS 'Worst Cash Crunch since 2010
in Indian Banks' 787K/6 d; Vijay Sardana INSIGHTS 'Where did the money disappear from the banks?' 683K/4 d; Ulta Chasma '16 साल
बाद बैंकों में सबसे बड़ी कैश की कमी' 630K/6 d; Indian Express Hindi 534K + 360K/6 d; NewsBook 'Indian Banks Cash Crunch, Is Your
Money Safe?' 516K/4 d; RBI's Rs 1.5 lakh crore 14-day repo on 30 Dec keeps it live. Bigger but not chosen: PM 'Trump carpet'
rally (12.5M, party attack), Sheikh Hasina's return bid (≈12M, Bangladesh politics, still developing), INS Vikrant steel (5.0M,
old topic), protein powder (overlaps Special 5), bank cyber attacks (Special 8).

Voices / films: no downloadable owner clip of the RBI Governor on liquidity (RBI's X has the 4 Dec live-stream links on
YouTube – blocked from the cloud – and an old Feb 2026 highlights reel with stale rates, not used) → his words as published in
the 4 Dec statement as quote cards over RBI's own photos. Films = the Finance Minister's own X uploads already re-hosted in
english/features/films/ (contact sheets looked at and transcribed for Specials 6 and 7): ff_fastest (Lok Sabha, Sansad TV feed,
Sansad's own strap burnt in → no VNN strap), bk_history and bk_strengths (PSB Confluence 2026), bk_health (Toronto).
Photos: RBI (X) Governor, policy poster, bankers' meeting, Data Centre inauguration by the PM (25 Oct 2026); Nirmala
Sitharaman Office (X) PSB Confluence / PSB review; Ministry of Finance (X); Bank of Baroda, PNB (X). No outlet clips, no stock."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
RBI = "Reserve Bank of India (X) • File photo"
NSO = "Nirmala Sitharaman Office (X) • File photo"
SANSAD = " • Sansad TV feed"
MEDIA = {
    # --- films (Finance Minister's own X videos, trimmed, re-hosted unchanged) ---
    "f_fastest": {"image": FILMS.format("ff_fastest.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video" + SANSAD},
    "f_history": {"image": FILMS.format("bk_history.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_health": {"image": FILMS.format("bk_health.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • Toronto"},
    "f_strengths": {"image": FILMS.format("bk_strengths.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    "f_transform": {"image": FILMS.format("bk_transform.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video • PSB Confluence 2026"},
    # --- RBI ---
    "rbi_gov": {"image": X.format("HZ5iGC-bwAAAZ18"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_slbc": {"image": X.format("HZ5iGC1agAAMNZP"), "credit": RBI + " • State Level Bankers' Committee"},
    "rbi_meet": {"image": X.format("HZvsCGNaQAAM1K4"), "credit": RBI + " • Meeting with bankers"},
    "rbi_sg": {"image": X.format("HZQJIE8bsAEffiE"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_sg3": {"image": X.format("HZQJIEqaMAA0_bN"), "credit": RBI + " • Investors in Singapore"},
    "rbi_poster": {"image": X.format("HYkmKONakAAtMcr"), "credit": RBI + " • Monetary policy, 4 December 2026", "textimg": True},
    "rbi_card": {"image": X.format("HaRz5P2boAA6CBl"), "credit": RBI, "textimg": True},
    "rbi_dc": {"image": X.format("HVkpK1jboAAccVV"), "credit": RBI + " • RBI Data Centre, Bhubaneswar"},
    "rbi_dc2": {"image": X.format("HVkpK1taAAAkDL7"), "credit": RBI + " • RBI Data Centre, Bhubaneswar"},
    "rbi_dc_pm": {"image": X.format("HVkpK1taoAA43T4"), "credit": RBI + " • Prime Minister Narendra Modi, Bhubaneswar"},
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

S_WEEK = ("RBI money market operations data as reported ; Moneylife 23 Dec 2026 (deficit Rs 3.4 lakh crore on 21 Dec per a Bloomberg "
          "Economics index, largest since March 2010; ~Rs 2.85 lakh crore on 16 Dec; advance tax ~Rs 2 lakh crore on 15-16 Dec; RBI's "
          "comfort zone about plus or minus 1% of NDTL) ; Business Today 22 Dec 2026 (Rs 3.4 lakh crore on 21 Dec, up from Rs 2.5 lakh "
          "crore on 16 Dec; call rate 6.21% on 16 Dec) ; Startup Originals 28 Dec 2026 from RBI data (net injection Rs 3.84 lakh crore on "
          "23 Dec, Rs 3.55 lakh crore on 26 Dec; call rate 6.15% on 23 Dec; 14-day VRR 16 Dec Rs 2 lakh crore notified, Rs 1,83,708 "
          "crore allotted) ; Shankar IAS 25 Dec 2026 (call rate 5.84% on 14 Dec, 6.15% on 23 Dec) ; "
          "https://www.moneylife.in/article/explainer-what-does-the-worst-cash-crunch-for-banks-since-2010-mean/82547.html ; "
          "https://www.businesstoday.in/latest/economy/story/bt-explainer-indias-banking-liquidity-deficit-hits-17-year-high-of-rs-3-4-lakh-crore-whats-behind-the-cash-crunch-574971-2026-12-22 ; "
          "https://startuporiginals.substack.com/p/indian-banks-went-from-a-1116-lakh ; "
          "https://www.shankariasparliament.com/current-affairs/indias-banking-system-liquidity-crunch")
S_WHERE = ("Moneylife 23 Dec 2026 (advance tax, GST, government cash balances ~Rs 5 lakh crore, currency demand, RBI forex sales) ; "
           "Business Standard 4 Dec 2026 (Governor: government cash balances about Rs 6 trillion; currency in circulation +Rs 58,153 "
           "crore Oct, +Rs 72,314 crore Nov) ; Business Today 25 Dec 2026 (SBI's Soumya Kanti Ghosh: counting government balances, "
           "system surplus ~Rs 5.3 lakh crore; advance tax collections +14.3%) ; Shankar IAS 25 Dec 2026 (GST payments above Rs 2 lakh "
           "crore from 20 Dec) ; https://www.moneylife.in/article/explainer-what-does-the-worst-cash-crunch-for-banks-since-2010-mean/82547.html ; "
           "https://www.business-standard.com/finance/news/rbi-to-use-liquidity-tools-to-keep-call-rate-close-to-repo-rate-malhotra-126120401159_1.html ; "
           "https://www.businesstoday.in/india/story/whats-driving-the-deep-liquidity-squeeze-in-the-banking-sector-should-one-worry-575662-2026-12-25 ; "
           "https://www.shankariasparliament.com/current-affairs/indias-banking-system-liquidity-crunch")
S_FLOOD = ("RBI (X) 5 Jun and 5 Aug 2026 policy summaries (repo 5.25%) and 4 Dec 2026 summary (repo 6.00%, SDF 5.75%, MSF 6.25%) ; RBI "
           "Governor's Statement 4 Dec 2026 (CPI 6.1% in October, above the upper tolerance level for the first time in two years; "
           "average daily surplus Rs 1.4 lakh crore since the October meeting) ; Startup Originals 28 Dec 2026 (swap window 8 Jun; surplus "
           "Rs 11.16 lakh crore early Sep; 55 reverse repo auctions and OMO sales of Rs 1 lakh crore Aug-Oct; daily CRR 99% from 16 Oct; "
           "repo 5.50% on 7 Oct) ; Business Today 25 Dec 2026 (surplus ~Rs 11 lakh crore in August; swing of over 5 percentage points of "
           "NDTL) ; Daily Financial 17 Dec 2026 (repo 5.50% on 7 Oct, 6.00% on 4 Dec) ; https://x.com/RBI/status/2128721086288453795 ; "
           "https://x.com/RBI/status/2084877195152093200 ; "
           "https://images.assettype.com/banco-news/2026-12-04/8nwp4z5s/Governor_s_Statement__December_4__2026.pdf ; "
           "https://startuporiginals.substack.com/p/indian-banks-went-from-a-1116-lakh ; "
           "https://www.businesstoday.in/india/story/whats-driving-the-deep-liquidity-squeeze-in-the-banking-sector-should-one-worry-575662-2026-12-25 ; "
           "https://flattrade.in/kosh/rbi-delivers-a-decisive-50-bps-rate-hike-to-6-0-key-takeaways-from-governor-sanjay-malhotras-december-2026-policy-statement/")
S_RACE = ("Startup Originals 28 Dec 2026 from RBI data (credit growth 20.3%, deposit growth 16.8% in the year to 30 Nov; CD rates 7.33% "
          "after the October policy vs 6.34% before) ; Shankar IAS 25 Dec 2026 (credit 20.3%, deposits 16.8%) ; Business Today 22 Dec "
          "2026 (credit 19.3%, deposits 16.4% to 15 Nov) ; Business Today 25 Dec 2026 and Moneylife 23 Dec 2026 (certificates of "
          "deposit worth Rs 6.65 lakh crore mature Dec 2026-Mar 2027, India Ratings) ; Business Standard 4 Dec 2026 (CD 7.33%, CP "
          "7.70%) ; The Federal (FM urged bankers to focus on core banking and deposits) ; "
          "https://startuporiginals.substack.com/p/indian-banks-went-from-a-1116-lakh ; "
          "https://www.shankariasparliament.com/current-affairs/indias-banking-system-liquidity-crunch ; "
          "https://www.moneylife.in/article/explainer-what-does-the-worst-cash-crunch-for-banks-since-2010-mean/82547.html ; "
          "https://www.business-standard.com/finance/news/rbi-to-use-liquidity-tools-to-keep-call-rate-close-to-repo-rate-malhotra-126120401159_1.html ; "
          "https://newsonair.gov.in/fm-nirmala-sitharaman-urges-banks-to-introduce-innovative-nri-deposit-products/")
S_RBI = ("RBI press release 2026-2027/1805 (14-day VRR on 30 Dec 2026, notified Rs 1,50,000 crore, 9:30-10:00 am, reversal 13 Jan 2027) ; "
         "Tulsian 29 Dec 2026 and Best Current Affairs (same release) ; RBI Governor's Statement 4 Dec 2026 ('We shall continue to provide "
         "sufficient liquidity to the banking system') ; Business Standard 4 Dec 2026 (Governor: endeavour to keep the operating target "
         "as closely as possible to the repo rate) ; Startup Originals 28 Dec 2026 (daily CRR back to 90% from 1 Dec; 16 Dec VRR) ; "
         "Moneylife 23 Dec 2026 (overnight VRRs; Steve Hanke's criticism; analysts favour OMO purchases; India Ratings) ; Business Today "
         "25 Dec 2026 (Prasanna Tantri, ISB: temporary; Karan Gupta, India Ratings) ; "
         "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64283 ; "
         "https://news.tulsian.ai/news/macro/rbi-announces-1-50-000-crore-14-day-vrr-auction.html ; "
         "https://bestcurrentaffairs.com/rbi-to-conduct-14-day-variable-rate-repo-vrr-auction-under-laf-on-december-30-2026/ ; "
         "https://images.assettype.com/banco-news/2026-12-04/8nwp4z5s/Governor_s_Statement__December_4__2026.pdf ; "
         "https://www.business-standard.com/finance/news/rbi-to-use-liquidity-tools-to-keep-call-rate-close-to-repo-rate-malhotra-126120401159_1.html ; "
         "https://www.moneylife.in/article/explainer-what-does-the-worst-cash-crunch-for-banks-since-2010-mean/82547.html ; "
         "https://www.businesstoday.in/india/story/whats-driving-the-deep-liquidity-squeeze-in-the-banking-sector-should-one-worry-575662-2026-12-25")
S_SAFE = ("RBI Governor's Statement 4 Dec 2026 (GNPA 1.52% and CRAR 17.63% in September 2026; LCR 132.20% end-September) ; RBI Report "
          "on Trend and Progress of Banking in India 2025-26, 28 Dec 2026, via PTI/ETV Bharat and Elets BFSI (GNPA 1.5% end-September "
          "2026, multi-decadal low; CRAR 17.6%) ; DICGC (deposit insurance Rs 5 lakh per depositor per bank, since 4 Feb 2020) ; "
          "Business Today 25 Dec 2026 (banks parking over Rs 1 lakh crore in the SDF) ; "
          "https://images.assettype.com/banco-news/2026-12-04/8nwp4z5s/Governor_s_Statement__December_4__2026.pdf ; "
          "https://bfsi.eletsonline.com/ ; https://dicgc.org.in/FAQs ; "
          "https://www.dicgc.org.in/node/120 ; "
          "https://www.businesstoday.in/india/story/whats-driving-the-deep-liquidity-squeeze-in-the-banking-sector-should-one-worry-575662-2026-12-25")
S_YOU = ("Upstox 16 Dec 2026 and BW Businessworld (SBI FD rates from 15 Dec 2026: 1-2 years 6.25% to 6.50%, 2-3 years 6.40% to 6.65%, "
         "seniors 2-3 years 7.15%) ; Daily Financial 17 Dec 2026 (HDFC Bank from 16 Dec: 2 years 1 day-3 years 6.55% to 6.90%, seniors "
         "7.50%) ; RBI repo 5.25% to 6.00% since October (RBI X) ; EMI maths: Rs 50 lakh, 20 years, 8.00% = Rs 41,822; 8.75% = Rs 44,186 "
         "(standard formula, VNN calculation) ; Moneylife 23 Dec 2026 and Business Today 25 Dec 2026 (relief depends on government "
         "spending; RBI may step in further in Jan-Mar) ; "
         "https://upstox.com/news/personal-finance/investing/state-bank-of-india-hikes-fixed-deposit-rates-by-up-to-30-bps-check-revised-sbi-fd-interest-rates-for-general-and-senior-citizens-effective-15-december-2026/article-205028/ ; "
         "https://www.businessworld.in/article/sbi-raises-fd-rates-by-up-to-30-bps-from-december-15-638317 ; "
         "https://dailyfinancial.in/fd-rates-after-the-sbi-and-hdfc-bank-hikes-which-tenure-pays-most-now-and-does-it-beat-6-inflation/ ; "
         "https://x.com/RBI/status/2128721086288453795 ; "
         "https://www.businesstoday.in/latest/economy/story/bt-explainer-indias-banking-liquidity-deficit-hits-17-year-high-of-rs-3-4-lakh-crore-whats-behind-the-cash-crunch-574971-2026-12-22")

CH = [
 ch("INDIA", "Mumbai", "The week the cash ran short", "Act one. The week the cash ran short.",
    "Rs 3.4 LAKH CR", "short, worst since 2010", ["Tax week", "Worst since 2010", "RBI lends"], S_WEEK, [
   ("In the middle of December, India's banks woke up to find their cash drawers lighter than they had been in almost seventeen years.", "pnb_door"),
   ("Not the notes in your local branch, but the money banks keep to settle with each other, every single day.", ("f_strengths", 4)),
   ("On the fifteenth and sixteenth of December, companies paid about two lakh crore rupees in advance tax.", FX(type="number", value=2, prefix="Rs ", suffix=" LAKH CR", label="advance tax paid in two days, about", sub="15 and 16 December 2026", kicker="The trigger")),
   ("Days later, a large round of GST payments followed.", FX(type="title", kicker="Then", text="The GST outflow")),
   ("By the twenty-first, banks as a whole were short by three point four lakh crore rupees.", FX(type="number", value=3.4, dec=1, prefix="Rs ", suffix=" LAKH CR", label="banking system cash shortfall", sub="21 December 2026", kicker="The gap")),
   ("That was the biggest shortfall since March twenty ten.", FX(type="number", value=17, label="years: the worst squeeze since March 2010", sub="banking system liquidity", kicker="A record")),
   ("Two days later, the Reserve Bank had to lend the system close to three point eight four lakh crore rupees, net, in a single day.", FX(type="number", value=3.84, dec=2, prefix="Rs ", suffix=" LAKH CR", label="net cash lent by the RBI to banks", sub="23 December 2026 • RBI data", kicker="Peak")),
   ("Banks then started paying each other more for overnight money than the Reserve Bank's own policy rate.", "rbi_meet"),
   ("The overnight call rate, which sat at five point eight four per cent on the fourteenth, rose to six point one five.", FX(type="versus", title="Overnight call rate, per cent", left=["5.84", "14 DEC"], right=["6.15", "23 DEC"], note="Repo rate: 6.00% • RBI data")),
   ("On social media, the headlines were alarming: cash crunch, banking crisis, where did the money go?", ("f_strengths", 12)),
   ("Millions of people watched those videos in a week.", FX(type="number", value=4.7, dec=1, suffix="M", label="views this week on cash-crunch videos, about", sub="top YouTube explainers • 30 December 2026", kicker="The worry")),
   ("So, has India's money vanished?", FX(type="title", kicker="The question", text="Where did the money go?")),
   ("The short answer is no.", "rbi_gov"),
   ("To see why, you have to follow the money out of your bank account, and into one very special account in Mumbai.", "rbi_card"),
 ]),
 ch("INDIA", "Mumbai and New Delhi", "Where did the money go?", "Act two. Where did the money go?",
    "Rs 6 LAKH CR", "sitting with the government", ["Tax to the treasury", "Cash in pockets", "Dollars sold"], S_WHERE, [
   ("Picture a company in Pune paying its advance tax, the instalment it pays every quarter on the profit it expects to make.", "outreach"),
   ("The money leaves its bank, and lands in the government's account, which is kept at the Reserve Bank.", FX(type="title", kicker="The journey", text="From your bank to the RBI")),
   ("For the banks, that money is gone, until the government spends it again on salaries, roads and contracts.", ("f_history", 6)),
   ("This year, the government was slower to spend, so the money paid in was not flowing back out to the banks as quickly.", "fm_sk"),
   ("In early December, the Governor said about six lakh crore rupees of the system's cash was effectively sitting with the government.", FX(type="number", value=6, prefix="Rs ", suffix=" LAKH CR", label="parked in government cash balances, about", sub="RBI Governor • 4 December 2026", kicker="Parked")),
   ("The second leak was in our own pockets.", "bob_women"),
   ("During the festive months, people took out far more cash than usual.", FX(type="versus", title="Extra cash taken out, Rs crore", left=["58,153", "OCTOBER"], right=["72,314", "NOVEMBER"], note="Currency in circulation • RBI")),
   ("Every note that leaves a bank is money that bank can no longer lend.", "pnb_branch"),
   ("The third leak was the rupee.", "rbi_sg3"),
   ("To stop the rupee from falling too fast, the Reserve Bank sold dollars, and every dollar it sells pulls rupees out of the system.", FX(type="title", kicker="Defending the rupee", text="Dollars out, rupees in")),
   ("The State Bank's chief economist, Soumya Kanti Ghosh, points out that if the government's cash is counted, the system is still in surplus.", FX(type="number", value=5.3, dec=1, prefix="Rs ", suffix=" LAKH CR", label="surplus, if government cash is counted", sub="SBI Research estimate", kicker="The other view")),
   ("So the money has not vanished.", FX(type="title", kicker="The answer", text="Not lost. Parked.")),
   ("It has moved, and some of it is waiting in a government account.", "rbi_dc2"),
   ("But that is only half the story, because a few months ago, the banks had the opposite problem.", "rbi_sg"),
 ]),
 ch("INDIA", "Mumbai", "Too much money", "Act three. Too much money.",
    "Rs 11 LAKH CR", "surplus a few months ago", ["A flood of dollars", "Mopping up", "Rates go up"], S_FLOOD, [
   ("Go back to the summer, when the problem was the very opposite of today.", ("f_fastest", 2)),
   ("A war in the Gulf had pushed oil prices up and the rupee down, and the Reserve Bank opened a special window to pull in dollars from Indians abroad.", "rbi_sg3"),
   ("It worked, and billions of dollars poured in.", FX(type="title", kicker="June 2026", text="The dollar window opens")),
   ("Those dollars became rupees, and the banks were suddenly flooded with cash.", "bob_branch"),
   ("By early September, banks had about eleven lakh crore rupees more than they needed.", FX(type="number", value=11, prefix="Rs ", suffix=" LAKH CR", label="surplus cash in the banking system", sub="early September 2026 • RBI data", kicker="The flood")),
   ("Too much cash chasing too few goods can push prices up, and prices were already rising.", ("f_fastest", 12)),
   ("Retail inflation hit six point one per cent in October, above the Reserve Bank's upper limit for the first time in two years.", FX(type="number", value=6.1, dec=1, suffix="%", label="retail inflation in October 2026", sub="above the 6% upper limit • RBI", kicker="Prices")),
   ("So the Reserve Bank started mopping up the extra money.", "rbi_gov"),
   ("It ran dozens of auctions to soak up the extra cash, and sold government bonds worth a lakh crore rupees.", FX(type="number", value=55, label="auctions to absorb surplus cash", sub="August to October 2026 • plus bond sales of Rs 1 lakh crore", kicker="Mopping up")),
   ("It told banks to keep almost all of their required cash reserve with it every day, not just on average.", "rbi_card"),
   ("Then it raised interest rates, twice.", "rbi_poster"),
   ("The repo rate went from five point two five per cent to five point five in October, and to six per cent in December.", FX(type="timeline", title="The repo rate", items=[["Aug", "5.25%"], ["7 Oct", "5.50%"], ["4 Dec", "6.00%"]], active=3)),
   ("The plan was to cool things down slowly.", ("f_fastest", 24)),
   ("Then the tax week arrived, and the two forces collided.", FX(type="title", kicker="The collision", text="Tightening meets tax week")),
 ]),
 film("Lok Sabha, New Delhi", "Growth and prices", "Finance Minister Nirmala Sitharaman on growth and food inflation.", "f_fastest", 0, 40.5,
      "In this official video, Finance Minister Nirmala Sitharaman tells the Lok Sabha that India is now one of the biggest economies growing at the fastest rate, that when food inflation rises the government acts quickly, selling Bharat dal, atta and rice at affordable prices, and that results come with a lag.",
      S_FLOOD, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "Across India", "Loans racing deposits", "Act four. Loans racing deposits.",
    "20.3%", "credit growth", ["Loans at 20%", "Deposits at 17%", "Costlier money"], S_RACE, [
   ("There is a deeper reason the squeeze bites, and it has been building all year.", "psb_hall"),
   ("Indians are borrowing much faster than they are saving in banks.", ("f_history", 14)),
   ("In the year to November, bank loans grew by twenty point three per cent.", FX(type="number", value=20.3, dec=1, suffix="%", label="growth in bank loans", sub="year to 30 November 2026 • RBI data", kicker="Loans")),
   ("Deposits grew by sixteen point eight per cent.", FX(type="versus", title="Growth in the year to November", left=["20.3%", "LOANS"], right=["16.8%", "DEPOSITS"], note="Scheduled commercial banks • RBI data")),
   ("When loans outrun deposits, banks must fill the gap with borrowed money, and borrowed money costs more.", "bob_village"),
   ("The rating agency India Ratings expects loan growth to cool from about twenty per cent in the second half of this financial year, because funds are now tighter and dearer.", "sk_review"),
   ("Many savers have also moved money into mutual funds and shares, chasing higher returns.", "rbi_sg3"),
   ("The Finance Minister has repeatedly asked banks to go back to their core business: collecting deposits and lending them well.", "psb_podium"),
   ("Banks now have to roll over a mountain of short-term borrowing.", "rbi_meet"),
   ("Certificates of deposit worth about six point six five lakh crore rupees fall due between December and March.", FX(type="number", value=6.65, dec=2, prefix="Rs ", suffix=" LAKH CR", label="bank certificates of deposit falling due", sub="December 2026 to March 2027 • India Ratings", kicker="To repay")),
   ("And that money has become dearer.", "pnb_branch"),
   ("For the banks, it all points one way: they have to win back the ordinary saver.", "bob_women"),
   ("The rate banks paid on three-month certificates of deposit jumped from about six point three to seven point three per cent after the October policy.", FX(type="versus", title="Three-month CD rate, per cent", left=["6.34", "BEFORE"], right=["7.33", "AFTER OCT"], note="RBI • Governor, 4 December 2026")),
   ("In her own words, the Finance Minister has said what she expects from banks in this race for funds.", ("f_history", 0)),
 ]),
 film("New Delhi", "Credit that is timely", "Finance Minister Nirmala Sitharaman on what banks are for.", "f_history", 0, 55.6,
      "In this official video, Finance Minister Nirmala Sitharaman says public sector banks have historically ensured the flow of credit to the priority sector and financial inclusion, that credit to farmers, small businesses and weaker sections remains a top priority, and that success should be judged by whether credit is timely, adequate and productive.",
      S_RACE, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • PSB Confluence 2026"}),
 ch("INDIA", "Mumbai", "The Reserve Bank steps in", "Act five. The Reserve Bank steps in.",
    "Rs 1.5 LAKH CR", "14-day loan to banks", ["Sufficient liquidity", "Auctions", "Critics speak"], S_RBI, [
   ("On the fourth of December, Governor Sanjay Malhotra made the central bank's promise in plain words.", "rbi_gov"),
   ("We shall continue to provide sufficient liquidity to the banking system, he said.", FX(type="quote", text="We shall continue to provide sufficient liquidity to the banking system.", name="Sanjay Malhotra", role="Governor, Reserve Bank of India • 4 December 2026")),
   ("He also said the Reserve Bank would try to keep the overnight rate as close as possible to the repo rate of six per cent.", FX(type="number", value=6, dec=2, suffix="%", label="the target for overnight money", sub="the repo rate • RBI", kicker="The anchor")),
   ("From the first of December, banks were again allowed more room on their daily cash reserve.", ("f_transform", 4)),
   ("On the sixteenth, the Reserve Bank offered two lakh crore rupees for fourteen days, and banks took almost all of it.", FX(type="versus", title="Rs crore, 16 December auction", left=["2.00L", "OFFERED"], right=["1.84L", "TAKEN"], note="14-day variable rate repo • RBI")),
   ("In the days that followed, it ran overnight auctions, again and again.", "rbi_card"),
   ("And on the thirtieth, it offered another one and a half lakh crore rupees, to be repaid on the thirteenth of January.", FX(type="number", value=1.5, dec=1, prefix="Rs ", suffix=" LAKH CR", label="offered to banks for 14 days", sub="30 December 2026 • repaid 13 January 2027", kicker="The latest")),
   ("These are loans, not gifts: banks pledge government bonds and pay interest.", FX(type="title", kicker="How it works", text="Cash against bonds")),
   ("The Reserve Bank has not yet bought bonds outright, which would add cash for good.", "rbi_slbc"),
   ("That is a deliberate choice, because with inflation above six per cent, permanent cash could stoke prices further.", ("f_transform", 14)),
   ("Not everyone agrees.", FX(type="title", kicker="The other side", text="Too tight?")),
   ("The American economist Steve Hanke says the central bank has left India with both an inflation problem and a cash problem.", FX(type="quote", text="An inflation problem and a cash shortage problem.", name="Steve Hanke", role="Economist, Johns Hopkins University")),
   ("Rating agency India Ratings and many market economists want bond purchases to bring durable relief.", "rbi_sg3"),
   ("Others, like Professor Prasanna Tantri of the Indian School of Business, say this is a temporary, tax-driven squeeze that will ease when the government spends.", "rbi_dc"),
 ]),
 ch("INDIA", "Your bank", "Is your money safe?", "Act six. Is your money safe?",
    "1.52%", "bad loans, multi-decade low", ["Liquidity, not solvency", "Strong buffers", "Rs 5 lakh cover"], S_SAFE, [
   ("If you have an FD or a savings account, here is the question that matters most.", "bob_women"),
   ("A cash crunch is not a bank failure.", FX(type="title", kicker="Know the difference", text="Short of cash, not of money")),
   ("It is like a healthy family waiting for salary day: rich on paper, short of cash for a few days.", "bob_village"),
   ("The banks' own health is the strongest in decades.", "rbi_slbc"),
   ("Bad loans were just one point five two per cent of all loans in September.", FX(type="number", value=1.52, dec=2, suffix="%", label="gross bad loans of banks", sub="September 2026 • lowest in decades • RBI", kicker="Bad loans")),
   ("A year earlier, they were two point zero five per cent.", FX(type="versus", title="Gross bad loans, per cent", left=["2.05", "SEP 2025"], right=["1.52", "SEP 2026"], note="Scheduled commercial banks • RBI")),
   ("Banks hold capital of seventeen point six three per cent of their risk-weighted loans, far above the rule book.", FX(type="number", value=17.63, dec=2, suffix="%", label="capital adequacy of banks", sub="September 2026 • far above the minimum • RBI", kicker="Capital")),
   ("And they hold enough easy-to-sell assets to cover a month of heavy withdrawals, one point three times over.", FX(type="number", value=132.2, dec=1, suffix="%", label="liquidity coverage ratio of banks", sub="end-September 2026 • minimum 100% • RBI", kicker="Buffer")),
   ("Some banks even had more than a lakh crore rupees spare, parked with the Reserve Bank overnight.", "rbi_meet"),
   ("In other words, this squeeze is about timing, not about whether your bank can pay you back.", FX(type="title", kicker="In short", text="Timing, not safety")),
   ("And if a bank ever did fail, your deposits are insured.", "pnb_door"),
   ("The Deposit Insurance and Credit Guarantee Corporation covers up to five lakh rupees per depositor, per bank.", FX(type="number", value=5, prefix="Rs ", suffix=" LAKH", label="deposit insurance per depositor, per bank", sub="savings, FD, current and RD accounts • DICGC", kicker="Insured")),
   ("That covers the full balance of the vast majority of Indian depositors.", "bob_branch"),
   ("The Finance Minister has made the same point about the health of Indian banks.", ("f_health", 3)),
 ]),
 film("Toronto, Canada", "The healthiest in years", "Finance Minister Nirmala Sitharaman on the state of Indian banks.", "f_health", 0, 42,
      "In this official video, Finance Minister Nirmala Sitharaman says not a single Indian bank now has net bad loans above one per cent, that Indian banks are in their healthiest position, and that this came from years of government effort to reform them and bring professional management.",
      S_SAFE, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • Toronto"}),
 ch("INDIA", "Your home", "What it means for you", "Act seven. What it means for you.",
    "6.65%", "SBI two-year FD", ["Better FDs", "Dearer EMIs", "What to watch"], S_YOU, [
   ("So what does the cash crunch mean for your money?", "outreach"),
   ("For savers, it is good news.", FX(type="title", kicker="Savers", text="Banks want your deposits")),
   ("Banks are competing for deposits again, and fixed deposit rates are rising.", "pnb_branch"),
   ("State Bank of India raised its two-to-three-year rate from six point four to six point six five per cent.", FX(type="versus", title="SBI FD, 2 to 3 years, per cent", left=["6.40", "BEFORE"], right=["6.65", "15 DEC"], note="Senior citizens: 7.15% • below Rs 3 crore")),
   ("HDFC Bank now pays up to seven and a half per cent to senior citizens.", FX(type="number", value=7.5, dec=2, suffix="%", label="HDFC Bank FD for senior citizens", sub="2 years 1 day to 3 years • from 16 December 2026", kicker="Seniors")),
   ("For borrowers, the news is harder.", FX(type="title", kicker="Borrowers", text="EMIs are rising")),
   ("Most new home loans are linked to the repo rate, which has risen by three-quarters of a percentage point since October.", "bob_branch"),
   ("On a fifty lakh rupee, twenty-year home loan, that adds more than two thousand three hundred rupees to the monthly EMI.", FX(type="versus", title="EMI, Rs 50 lakh, 20 years", left=["41,822", "AT 8%"], right=["44,186", "AT 8.75%"], note="VNN calculation • monthly EMI in rupees")),
   ("Small businesses and companies that borrow for a few weeks or months at a time are already paying more for that money.", "outreach"),
   ("Here is what to watch next.", FX(type="timeline", title="What to watch", items=[["13 Jan", "RBI loan repaid"], ["Jan", "Govt spending"], ["1 Feb", "Union Budget"], ["Feb", "RBI policy"]], active=1)),
   ("If the government spends faster in January, cash will flow back to the banks, and the squeeze should ease.", "fm_sk"),
   ("If not, the Reserve Bank has said it will keep stepping in.", "rbi_gov"),
   ("A few months ago, banks had eleven lakh crore rupees too much; in December, nearly four lakh crore too little, and not a rupee of it has vanished.", FX(type="versus", title="Banking system cash, Rs lakh crore", left=["+11", "SEPTEMBER"], right=["-3.84", "23 DEC"], note="Surplus vs shortfall • RBI data")),
   ("The Finance Minister sums up what India's banks bring to that test.", ("f_strengths", 0)),
 ]),
 film("New Delhi", "What few can copy", "Finance Minister Nirmala Sitharaman on the strengths of public sector banks.", "f_strengths", 0, 34,
      "In this official video, Finance Minister Nirmala Sitharaman says public sector banks have advantages few institutions can replicate: a vast customer base, a wide branch network, presence everywhere, long experience and growing digital capabilities, which should turn into stronger competitive positions.",
      S_YOU, tag="IN THEIR OWN WORDS", speaker={"name": "Nirmala Sitharaman", "role": "Union Finance Minister • PSB Confluence 2026"}),
]

if __name__ == "__main__":
    d = feature(9, "bank_cash_crunch", "Where did the money go? India's bank cash crunch", "VNN Special",
                "A few months ago, India's banks had eleven lakh crore rupees more cash than they needed. Within weeks, that turned into a shortfall of nearly four lakh crore, the tightest squeeze in almost seventeen years. In this VNN Special: where the money really went, how the Reserve Bank is pumping cash back in, and what it means for your deposits, your loans and your EMI.",
                CH, MEDIA, youtube={
                    'title': "Bank Cash Crunch Explained: Worst Since 2010, Where Did the Money Go? RBI's Rs 1.5 Lakh Crore | VNN Special",
                    'hook': 'WHERE DID THE MONEY GO?', 'hook2': 'RS 3.8 LAKH CRORE SHORT',
                    'first': "Indian banks went from an Rs 11 lakh crore cash surplus to a Rs 3.4-3.8 lakh crore shortfall in December 2026, the worst since 2010. We explain advance tax and GST outflows, government cash balances, RBI's repo auctions (Rs 1.5 lakh crore on 30 December), rate hikes to 6%, and what it means for your FD, home loan EMI and deposit insurance.",
                    'tags': ['bank cash crunch', 'liquidity crisis India', 'banking liquidity deficit', 'RBI liquidity', 'worst cash crunch since 2010', 'RBI VRR auction', 'RBI repo rate 6%', 'advance tax liquidity', 'is my money safe in bank', 'deposit insurance 5 lakh', 'FD rates hike SBI', 'home loan EMI increase', 'credit deposit gap', 'Sanjay Malhotra', 'cash crunch explained'],
                    'hashtags': ['#CashCrunch', '#RBI', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'RBI & your money',
                    'trend_signal': "YouTube search, this week, by views (30 Dec 2026): bank cash crunch ≈ 4.7M – Nayi Parakh Clips 'Cash Crunch in Indian Banks' 1.21M/4 d; StudyIQ IAS 'Worst Cash Crunch since 2010 in Indian Banks' 787K/6 d; Vijay Sardana INSIGHTS 'Where did the money disappear from the banks?' 683K/4 d; Ulta Chasma 630K/6 d; Indian Express Hindi 534K + 360K/6 d; NewsBook 'Is Your Money Safe?' 516K/4 d",
                })
    d["feature"].update(made="30 Dec 2026", facts_as_of="30 Dec 2026 (RBI 14-day VRR of Rs 1.5 lakh crore on 30 Dec, reversal 13 Jan 2027; deficit Rs 3.4 lakh crore on 21 Dec, net injection ~Rs 3.84 lakh crore on 23 Dec; repo 6.00% from 4 Dec 2026; bank health Sep 2026; SBI/HDFC FD rates from 15-16 Dec 2026)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "9_bank_cash_crunch.json"), "w"), ensure_ascii=False, indent=1)
