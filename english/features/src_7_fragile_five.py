"""VNN Special 7 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: "From the Fragile Five to the top five" – External Affairs Minister S Jaishankar's line in his suo motu statements on
the PM's 10-17 Dec 2026 tour (Lok Sabha 21 Dec, Rajya Sabha 22 Dec 2026), told from the record: the 2013 taper tantrum
(Morgan Stanley's 'Fragile Five': Brazil, India, Indonesia, Turkey, South Africa; rupee record low 68.85 on 28 Aug 2013, -3.7%
in a day; CAD 4.8% of GDP / ~$88 bn in 2012-13; reserves a three-year low $274.8 bn in early Sept 2013; RBI swap windows
raised $34 bn), what changed (inflation target since 2016; CAD ~0.6% of GDP in 2025-26; reserves $700.87 bn on 18 Dec 2026;
PSB gross NPA 14.58% → 1.69%; GDP 7.9% in Q2 FY27), the 2026 oil-shock stress test (war involving Iran from 28 Feb 2026;
Brent near $120; rupee record low ~96.96 in May; RBI package 5 Jun, swap window from 8 Jun: FCNR(B) ~$133 bn, total
$143.5 bn by 18 Sep; record reserves $785.7 bn week to 4 Sep; CAD 2.0% in Q2 FY27; RBI FY27 growth forecast 7.5%), and the
honest maths of the ranking (government year-end review Dec 2025: 4th at $4.18 tn; IMF WEO Oct 2026: India 6th in 2026 at
$4.06 tn behind Japan $4.34 tn and the UK $4.27 tn, 4th in 2027 at $4.52 tn; 3rd by PPP; per capita ~$2,750) with the
objections stated fairly (rupee ~93, CPI 6.17% in Nov 2026 above the 6% limit, repo raised to 6% on 4 Dec 2026).

Slot 7 replaces Special 7 'Sixteen hours to Mumbai' (rail, made 4 Dec 2026, off air since ~12 Dec, retired by the 14 Dec
fresh-news decision, never uploaded; master stays in git history). Slots 2, 3 and 4 are off air but NOT on YouTube yet, so they
are not overwritten.

Trend signal (26 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): CNN-News18 'The World Treats You
Differently: Jaishankar On India's Rise From Fragile Five Economy' 14.95M/4 d (outlet – not used); The Deshbhakt 'Who Really
Benefits From India's Massive Trade Deals With US & EU?' 1.84M/6 d; Hype By Neharika 'Modi or Manmohan: Who handled economy
better?' 407K/4 d; Aman Sharma 'The $1 Trillion Race…' 541K/2 d; Capital TV / ANI / New Indian Express / Republic 'Fragile Five
to Top Five' clips. X: Nirmala Sitharaman Office 'Fragile Five' Lok Sabha clip (22 Dec). Bigger but not chosen: Netflix trailer,
Avengers Doomsday, IND v SL T20Is, PM's 'Trump carpet' rally remark (party attack), Sheikh Hasina's return (Bangladesh politics),
first woman CJI (due 2027), 114-Rafale deal (not signed).

Voices (owners' own X uploads of the Sansad TV feed, contact sheets looked at, speech by faster-whisper; Sansad TV's own name
strap is burnt in, so no VNN strap – as in Special 5's Sansad film). Downloaded from video.twimg.com (HLS), trimmed,
re-encoded under 3.8 MB, re-hosted in english/features/films/ (ff_*.mp4):
 - MEA India (X) status 2135087427694068178 – Jaishankar, Lok Sabha 21 Dec 2026: 190.0-241.6 s ('betting on India's growth …
   from the Fragile Five to the top five'); 1334.8-1399.3 s ('7.9% growth … weather the storms … looking for more options');
   1415.6-1472.4 s ('we did so on our terms … the diplomacy of New Bharat').
 - Nirmala Sitharaman Office (X) status 2135405948865020311 – FM, Lok Sabha 22 Dec 2026, Supplementary Demands opening:
   77.8-130.0 s (Rs 21,800 crore for fertilisers, prices rising, stocks adequate for the rabi).
 - Nirmala Sitharaman Office (X) status 2135406250703925276 – FM reply, Lok Sabha 22 Dec 2026: 72.1-112.6 s ('one of the
   biggest economies growing at the fastest rate … food inflation … there will be a lag'). The clip's earlier lines naming a
   party are NOT used.
No RBI video of the Governor in downloadable form this month (RBI's X has none; YouTube blocked from the cloud) → RBI's own
photos. Photos: Narendra Modi (X) Prague, Ottawa, Miami, Brussels; RBI (X) Governor in Singapore 11 Dec, SLBC 19 Dec, MSME 17
Dec; MyGov India and PIB India (X) GDP cards. No outlet clips, no stock."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
FILMS = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/english/features/films/{}"
NMP = "Narendra Modi (X) • File photo"
RBI = "Reserve Bank of India (X) • File photo"
SANSAD = " • Sansad TV feed • Lok Sabha"
MEDIA = {
    # --- films (owners' own X videos, trimmed, re-hosted unchanged) ---
    "f_fragile": {"image": FILMS.format("ff_fragile.mp4"), "credit": "MEA India (X) • File video" + SANSAD},
    "f_world": {"image": FILMS.format("ff_world.mp4"), "credit": "MEA India (X) • File video" + SANSAD},
    "f_terms": {"image": FILMS.format("ff_terms.mp4"), "credit": "MEA India (X) • File video" + SANSAD},
    "f_shock": {"image": FILMS.format("ff_shock.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video" + SANSAD},
    "f_fastest": {"image": FILMS.format("ff_fastest.mp4"), "credit": "Nirmala Sitharaman Office (X) • File video" + SANSAD},
    # --- the Prime Minister's tour ---
    "pm_prague": {"image": X.format("HZO0R5ObYAAdbGM"), "credit": NMP + " • Prague"},
    "pm_prague2": {"image": X.format("HZO0R5QbIAAPzyY"), "credit": NMP + " • Prague"},
    "pm_ottawa": {"image": X.format("HZYzsBdaUAEsELc"), "credit": NMP + " • Ottawa"},
    "pm_miami": {"image": X.format("HZiFhkHaUAA5EtP"), "credit": NMP + " • Miami"},
    "pm_shake": {"image": X.format("HZiFi1ybsAAL1u5"), "credit": NMP + " • Miami"},
    "pm_brussels": {"image": X.format("HZrKFZ9aQAAABpv"), "credit": NMP + " • Brussels"},
    "eu_family": {"image": X.format("HZtiTVhbcAAgAUJ"), "credit": NMP + " • Brussels"},
    "eu_walk": {"image": X.format("HZtiTVaakAAdUX5"), "credit": NMP + " • Brussels"},
    # --- RBI ---
    "rbi_sg1": {"image": X.format("HZQJIE8bsAEffiE"), "credit": RBI + " • Governor in Singapore"},
    "rbi_sg2": {"image": X.format("HZQJIEhaAAAF1UU"), "credit": RBI + " • Governor in Singapore"},
    "rbi_sg3": {"image": X.format("HZQJIEqaMAA0_bN"), "credit": RBI + " • Investors in Singapore"},
    "rbi_sg4": {"image": X.format("HZQJIEkaMAAaAqj"), "credit": RBI + " • Governor in Singapore"},
    "rbi_sg5": {"image": X.format("HZQJIEsa4AAMzrY"), "credit": RBI + " • Governor in Singapore"},
    "rbi_slbc": {"image": X.format("HZ5iGC-bwAAAZ18"), "credit": RBI + " • Governor Sanjay Malhotra"},
    "rbi_slbc2": {"image": X.format("HZ5iGC1agAAMNZP"), "credit": RBI + " • State Level Bankers' Committee"},
    "rbi_msme": {"image": X.format("HZvsCGNaQAAM1K4"), "credit": RBI + " • Meeting with bankers"},
    "rbi_card": {"image": X.format("HaRz5P2boAA6CBl"), "credit": "Reserve Bank of India (X) • File photo", "textimg": True},
    # --- government data cards ---
    "mg_79": {"image": X.format("HYYDCvKagAAupIG"), "credit": "MyGov India (X) • File photo", "textimg": True},
    "mg_zoom": {"image": X.format("HYYDCvcbgAAFUAr"), "credit": "MyGov India (X) • File photo", "textimg": True},
    "mg_people": {"image": X.format("HYYDCv1aoAEgFGh"), "credit": "MyGov India (X) • File photo", "textimg": True},
    "mg_bse": {"image": X.format("HYnobszasAA5eGP"), "credit": "MyGov India (X) • File photo", "textimg": True},
    "mg_port": {"image": X.format("HYnobtCacAAmB1G"), "credit": "MyGov India (X) • File photo", "textimg": True},
    "pib_bg": {"image": X.format("HYbfJEdbcAE99wN"), "credit": "PIB India (X) • Backgrounder", "textimg": True},
}

def FX(**k): return {"fx": k}

S_NOW = ("Tribune / ANI 22 Dec 2026 (Jaishankar, Rajya Sabha: 'When you move from the Fragile Five to the Top Five, the world obviously "
         "treats you very differently'; hat-trick of FTAs) ; Millennium Post 23 Dec 2026 (suo motu statement on the 10-17 Dec visit to the "
         "Czech Republic, Canada, the US and Belgium) ; The Federal 21 Dec 2026 (Lok Sabha statement; 'Fragile Five' to 'Top Five') ; Eastern "
         "Mirror 21 Dec 2026 (EU FTA signed, Canada CEPA negotiations concluded, US interim deal substantially concluded) ; MEA India (X) Lok "
         "Sabha video 21 Dec 2026 ; YouTube search 26 Dec 2026 (14.95M views in 4 days on one clip) ; "
         "https://www.tribuneindia.com/news/world/hat-trick-of-trade-deals-eam-jaishankar-calls-ftas-landmark-economic-decisions-for-india ; "
         "https://www.millenniumpost.in/nation/from-fragile-five-to-top-five-world-sees-india-differently-eam-jaishankar-687967 ; "
         "https://thefederal.com/category/news/parliament-winter-session-day-1-live-updates-266866 ; "
         "https://www.easternmirrornagaland.com/winter-session-begins-with-govt-hailing-ftas-cong-uproar-over-tribal-rights-issue ; "
         "https://x.com/MEAIndia/status/2135087427694068178")
S_2013 = ("ThePrint (28 Aug 2013: rupee fell 3.7% in a day to a record 68.85; CAD 4.8% of GDP, $88 bn in 2012-13; oil basket near $108) ; "
          "Business Standard 12 Mar 2014 (Fragile Five per Morgan Stanley; 68.85 intra-day low on 28 Aug 2013) ; SCMP (Morgan Stanley coined "
          "'fragile five' – Turkey, South Africa, Brazil, India, Indonesia – during the 2013 taper tantrum) ; Business Standard 6 Dec 2013 "
          "(reserves hit a three-year low of $274.8 bn in early September; swap window opened 4 Sep) ; PTI / Business Standard 18 Dec 2013 "
          "(swap windows mopped up $34 bn) ; RBI Annual Report / Monetary Policy Report 2014 (forex inflows in excess of US$ 34 billion; "
          "import duty on gold) ; https://theprint.in/opinion/india-is-out-of-the-fragile-five-oil-shock-high-us-yields-cant-hit-it-like-in-2013/3107036/ ; "
          "https://business-standard.com/amp/article/finance/how-india-is-stacked-compared-with-fellow-fragile-economies-114031200016_1.html ; "
          "https://www.scmp.com/comment/insight-opinion/united-states/article/2162983/why-fragile-five-emerging-market-currencies ; "
          "https://www.business-standard.com/article/finance/forex-reserves-rise-by-5-bn-to-touch-291-3-bn-113120600761_1.html ; "
          "https://www.business-standard.com/amp/article/finance/no-plans-to-buy-forex-from-markets-rajan-113121800744_1.html ; "
          "https://website.rbi.org.in/documents/87730/39710577/0BUN101114_FL.pdf")
S_FIX = ("RBI (flexible inflation target 4% +/- 2% under the amended RBI Act, 2016) ; ThePrint (CAD about $25 bn, ~0.6% of GDP in 2025-26) ; "
         "RBI weekly statistical supplement via ANI 25 Dec 2026 and Hans India (reserves $700.869 bn, week to 18 Dec 2026) ; PIB 12 Dec 2024 "
         "(PSB gross NPA 14.58% in Mar 2018) ; Finance Ministry 18 Nov 2026 via Business Today (GNPA 1.69% Sept 2026) ; MoSPI via ANI and DD "
         "News 30 Nov 2026 (GDP +7.9% in Q2 2026-27; RBI estimate 7.2%) ; "
         "https://theprint.in/opinion/india-is-out-of-the-fragile-five-oil-shock-high-us-yields-cant-hit-it-like-in-2013/3107036/ ; "
         "https://www.aninews.in/news/business/forex-reserves-decline-usd-117-billion-to-usd-70087-billion-in-week-ended-december-18-rbi20261225184159/ ; "
         "https://www.thehansindia.com/business/forex-reserves-down-117-billion-in-a-week-1155887 ; "
         "https://pib.gov.in/PressReleasePage.aspx?PRID=2083695 ; "
         "https://www.businesstoday.in/industry/banks/story/psu-banks-post-record-rs-1-09-lakh-crore-profit-in-h1-fy27-bad-loans-hit-new-low-568264-2026-11-18 ; "
         "https://www.aninews.in/news/business/indias-gdp-grows-79-in-q2-fy27-nominal-gdp-expands-12520261130161922/ ; "
         "https://ddnews.gov.in/en/indias-gdp-grows-7-9-in-july-september-quarter-beats-estimates-pm-modi-calls-country-a-global-bright-spot/")
S_STORM = ("Wright Research (war involving Iran from late Feb 2026; rupee record low close to 96.96; India imports close to 90% of crude) ; "
           "TIGI (record low of 96.96 per dollar in May 2026; crude above $90 as the US-Iran conflict intensified) ; India Macro Indicators "
           "(oil shock; ~85% crude imported, half via Hormuz) ; AI Timeline / Multibagg (Brent briefly toward $120; record lows Mar-May) ; "
           "Nirmala Sitharaman Office (X) 22 Dec 2026 (Supplementary Demands: Rs 21,800 crore for fertilisers; prices rising; stocks adequate) ; "
           "https://www.wrightresearch.in/blog/rupee-near-100-what-defending-it-costs-and-how-far-the-rbi-can-go/ ; "
           "https://tigi.global/articles/the-rupee-s-long-slide-why-india-s-currency-keeps-flirting-with-its-record-low ; "
           "https://indiamacroindicators.co.in/resources/blogs/rupee-record-low-2026-what-indian-investors-should-know ; "
           "https://aitimeline.in/indian-rupee-timeline-2026-oil-shocks-rbi-defense-5965/ ; "
           "https://x.com/nsitharamanoffc/status/2135405948865020311")
S_TURN = ("Business Today 5 Jun 2026 (RBI Governor Sanjay Malhotra's package to attract foreign capital) ; ANI / Times of Oman 9 Jun 2026 "
          "(FCNR(B) swap facility from 8 Jun) ; Policy Circle (2026 swap at par – RBI bears the hedging cost) ; Entrepreneur India / Shankar "
          "IAS (inflows $143.5 bn by 18 Sep 2026; FCNR(B) nearly $133 bn, above market estimates) ; IANS via Punjab Kesari (all-time high "
          "$785.706 bn, week ended 4 Sep 2026) ; ETV Bharat / AIR News 24 Dec 2026 (rupee closed at 93.00) ; RBI via BW Businessworld and "
          "Adda247 (CAD $19.2 bn, 2.0% of GDP, Q2 2026-27) ; The Statesman / Angel One (4 Dec 2026: FY27 GDP forecast raised to 7.5%) ; "
          "https://www.businesstoday.in/latest/economy/story/rbi-monetary-policy-whatever-it-takes-to-defend-the-rupee-and-attract-foreign-capital-535156-2026-06-05 ; "
          "https://timesofoman.com/article/172773-rbi-launches-twin-usd-inr-forex-swap-facilities-to-attract-foreign-currency-inflows ; "
          "https://www.policycircle.org/opinion/nri-deposits-forex-safety-net/ ; "
          "https://india.entrepreneur.com/business-news/rbis-concessional-forex-swap-window-draws-usd-143-5-bn ; "
          "https://english.punjabkesari.com/business/indias-forex-reserves-stand-at-70087-billion ; "
          "https://www.etvbharat.com/en/business/rupee-vs-us-dollar-exchange-rate-on-december-24-2026-enn26122401004 ; "
          "https://www.businessworld.in/article/india-s-cad-widens-to-19-2-bn-reaches-2-of-gdp-in-q2-fy27-636168 ; "
          "https://www.thestatesman.com/business/rbi-monetary-policy-december-2026-repo-rate-raised-by-50-bps-to-6-gdp-forecast-upgraded-1503670520.html ; "
          "https://x.com/MEAIndia/status/2135087427694068178")
S_RANK = ("Government year-end review via AFP / Asharq Al-Awsat and Prothom Alo (30 Dec 2025: 'With GDP valued at $4.18 trillion, India has "
          "surpassed Japan') ; IMF World Economic Outlook Oct 2026 via Japan Daily Sun, ChartRival and Admiral Markets (2026: Japan $4.34 tn, UK "
          "$4.27 tn, India $4.06 tn; 2027: India $4.52 tn, UK $4.49 tn, Japan $4.47 tn; India growth 7.0%, Japan 0.7%, UK 1.3%; India 3rd by "
          "PPP, $19.19 tn; per capita $2,750) ; MoSPI via Angel One and Oneindia (CPI 6.17% Nov 2026, food 9.04%) ; RBI MPC 4 Dec 2026 via "
          "Drishti and Univest (repo raised 50 bps to 6%) ; Nirmala Sitharaman Office (X) 22 Dec 2026 Lok Sabha reply ; "
          "https://english.aawsat.com/business/5224873-india-overtakes-japan-worlds-4th-largest-economy ; "
          "https://en.prothomalo.com/business/global/9z0uojg0j7 ; "
          "https://japandailysun.com/business/u-k-and-indian-economies-set-to-overtake-japan-imf-says ; "
          "https://chartrival.com/countries/stories/india-vs-japan-economy ; "
          "https://admiralmarkets.com/education/articles/fundamental-analysys/largest-economies-in-the-world ; "
          "https://www.angelone.in/news/economy/india-s-retail-inflation-climbs-to-6-17-in-november-2026 ; "
          "https://www.oneindia.com/business/cpi-inflation-hits-6-17-in-november-marks-13th-straight-monthly-rise-in-india-highest-since-octob-8288869.html ; "
          "https://www.drishtiias.com/daily-updates/daily-news-analysis/rbi-monetary-policy-review-december-2026 ; "
          "https://x.com/nsitharamanoffc/status/2135406250703925276")
S_YOU = ("ETV Bharat / Free Press Kashmir 24 Dec 2026 (rupee 93.00) ; ThePrint (68.85 in Aug 2013) ; Drishti / Univest (repo 6%, 4 Dec 2026) ; "
         "RBI via ANI 25 Dec 2026 (reserves $700.87 bn) ; Special 8 facts (next GDP data, first advance estimates, 7 Jan 2027) ; Union Budget "
         "presented on 1 February (convention since 2017) ; MEA India (X) Lok Sabha video 21 Dec 2026 (closing reflection) ; "
         "https://freepresskashmir.news/2026/12/24/indian-rupee-closes-at-93-against-dollar-as-markets-weaken/ ; "
         "https://www.etvbharat.com/en/business/rupee-vs-us-dollar-exchange-rate-on-december-24-2026-enn26122401004 ; "
         "https://taxguru.in/rbi/rbi-raises-repo-rate-6-percent-december-2026-mpc-meeting.html ; "
         "https://www.nationpress.com/business/forex-reserves-slip-to-dollar70087-billion ; "
         "https://x.com/MEAIndia/status/2135087427694068178")

CH = [
 ch("INDIA", "New Delhi", "Fragile Five to top five", "Act one. Fragile Five to top five.",
    "TOP 5?", "the claim in Parliament", ["A line in the Lok Sabha", "Three trade deals", "Millions watching"], S_NOW, [
   ("In the Lok Sabha, External Affairs Minister S Jaishankar rose to give a statement.", ("f_fragile", 0)),
   ("It was about Prime Minister Narendra Modi's eight-day tour of four countries.", "pm_prague"),
   ("Prague, Ottawa, Miami and Brussels.", FX(type="timeline", title="Eight days, four stops", items=[["Prague", "Czech Republic"], ["Ottawa", "Canada"], ["Miami", "G20, USA"], ["Brussels", "European Union"]], active=4)),
   ("In Brussels, India signed a free trade agreement with the European Union.", "pm_brussels"),
   ("In Miami and in Ottawa, it concluded talks on trade deals with America and Canada.", "pm_ottawa"),
   ("The minister called it a hat-trick of trade deals.", FX(type="title", kicker="Three deals, one tour", text="A hat-trick of FTAs")),
   ("Then he said the line that has since been watched by millions.", ("f_fragile", 30)),
   ("When you move from the Fragile Five to the top five, he said, the world treats you very differently.", FX(type="quote", text="When you move from the Fragile Five to the Top Five, the world obviously treats you very differently.", name="Dr S Jaishankar", role="External Affairs Minister • Lok Sabha")),
   ("One news clip of that moment crossed fourteen million views on YouTube in four days.", FX(type="number", value=14.9, dec=1, suffix=" MN", label="views of one clip in four days", sub="YouTube • this week", kicker="Watched")),
   ("Fragile Five was never a compliment.", FX(type="title", kicker="Thirteen years ago", text="The Fragile Five")),
   ("It was a label stuck on India when its currency was falling and foreign money was running for the exit.", "pib_bg"),
   ("So how did India get off that list, and does the top five claim hold up?", FX(type="title", kicker="The question", text="Fragile Five to top five?")),
   ("First, here is how the minister put it.", ("f_fragile", 44)),
 ]),
 film("Lok Sabha, New Delhi", "Betting on India", "External Affairs Minister S Jaishankar on why the world is upgrading ties with India.", "f_fragile", 0, 51.6,
      "In this official video, External Affairs Minister S Jaishankar tells the Lok Sabha that many nations told India openly they are betting on its growth and transformation, that India is now seen as a trustworthy and reliable partner, and that when you move from the Fragile Five to the top five, the world treats you very differently.",
      S_NOW, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "Mumbai", "The summer the rupee broke", "Act two. The summer the rupee broke.",
    "68.85", "rupees per dollar, 2013", ["The taper tantrum", "Five fragile economies", "A $34 bn rescue"], S_2013, [
   ("In twenty thirteen, the head of America's central bank hinted that the era of cheap dollars would soon end.", FX(type="title", kicker="2013", text="The taper tantrum")),
   ("Investors pulled money out of emerging markets almost overnight.", "rbi_card"),
   ("The countries that depended most on foreign money were hit hardest.", FX(type="title", kicker="Hit hardest", text="Big deficits, borrowed dollars")),
   ("The bank Morgan Stanley grouped five of them under one name: the Fragile Five.", FX(type="title", kicker="The Fragile Five", text="Brazil • India • Indonesia • Turkey • South Africa")),
   ("On the twenty-eighth of August, the rupee fell nearly four per cent in a single day, to a record low of sixty-eight rupees and eighty-five paise to the dollar.", FX(type="number", value=68.85, dec=2, prefix="Rs ", label="per US dollar, a record low then", sub="28 August 2013 • down 3.7% in one day", kicker="Rupee")),
   ("India was buying far more from the world than it was selling.", "mg_port"),
   ("Its current account deficit had reached four point eight per cent of GDP, about eighty-eight billion dollars in one year.", FX(type="ring", value=4.8, dec=1, suffix="%", label="current account deficit, share of GDP", sub="2012-13 • about $88 billion", kicker="The gap")),
   ("Oil cost more than a hundred dollars a barrel, and Indians were importing gold in huge amounts.", FX(type="number", value=108, prefix="$", label="price of India's oil basket, near", sub="per barrel • 2013", kicker="Oil")),
   ("Prices at home were rising at close to ten per cent a year.", FX(type="number", value=10, suffix="%", label="consumer inflation, close to", sub="2013", kicker="Prices")),
   ("Foreign exchange reserves slipped to a three-year low of about two hundred and seventy-five billion dollars.", FX(type="number", value=274.8, dec=1, prefix="$", suffix=" BN", label="forex reserves, a three-year low", sub="early September 2013", kicker="Cushion")),
   ("The government raised the duty on gold, and the Reserve Bank opened a special window for dollar deposits from Indians abroad.", FX(type="title", kicker="The rescue", text="Gold curbs • NRI dollar window")),
   ("That window brought in thirty-four billion dollars, and the rupee steadied.", FX(type="number", value=34, prefix="$", suffix=" BN", label="raised through the 2013 swap windows", sub="NRI deposits and bank borrowings • Sept-Nov 2013", kicker="2013 window")),
   ("The crisis passed, but the label stuck, with a lesson: fix the gaps, build the cushion, tame prices.", FX(type="title", kicker="The lesson", text="Gaps • Cushion • Prices")),
   ("Over the next decade, that is what India set out to do.", ("f_world", 20)),
 ]),
 ch("INDIA", "New Delhi and Mumbai", "Building the cushion", "Act three. Building the cushion.",
    "$701 BN", "forex reserves today", ["An inflation target", "A smaller gap", "Cleaner banks"], S_FIX, [
   ("The first change was in how India fights rising prices.", "rbi_slbc2"),
   ("Since twenty sixteen, the law has given the Reserve Bank a target: four per cent inflation, with two points either side.", FX(type="number", value=4, suffix="%", label="inflation target, set by law", sub="tolerance band 2% to 6% • since 2016", kicker="The rule")),
   ("The second change was the gap with the world.", "mg_port"),
   ("In twenty twenty-five twenty-six, the current account deficit was about twenty-five billion dollars, roughly half a per cent of GDP.", FX(type="versus", title="Current account deficit, share of GDP", left=["4.8%", "2012-13"], right=["0.6%", "2025-26"], note="A smaller gap needs less foreign money")),
   ("Software, services and money sent home by Indians abroad now pay for much of what India imports.", ("f_world", 30)),
   ("The third change was the cushion itself.", "rbi_sg2"),
   ("India's foreign exchange reserves now stand at about seven hundred billion dollars.", FX(type="versus", title="Forex reserves", left=["$275B", "2013"], right=["$701B", "DEC 2026"], note="RBI • week to 18 December 2026")),
   ("That is about two and a half times the cushion of twenty thirteen.", FX(type="number", value=2.5, dec=1, suffix="x", label="the 2013 cushion", sub="forex reserves, then and now", kicker="Reserves")),
   ("The fourth change was in the banks, which had been weighed down by bad loans.", "rbi_msme"),
   ("Bad loans at government banks peaked above fourteen per cent in twenty eighteen, and are now below two per cent.", FX(type="versus", title="Bad loans, public sector banks", left=["14.6%", "2018"], right=["1.69%", "SEPT 2026"], note="Gross NPA ratio • Finance Ministry")),
   ("And growth kept coming, quarter after quarter.", "mg_zoom"),
   ("In the July to September quarter, the economy grew seven point nine per cent.", FX(type="number", value=7.9, dec=1, suffix="%", label="GDP growth, July to September 2026", sub="MoSPI • RBI had estimated 7.2%", kicker="Growth")),
   ("Then, in twenty twenty-six, all of this was put to the test.", FX(type="title", kicker="2026", text="The stress test")),
 ]),
 ch("WORLD", "West Asia", "The storm of twenty twenty-six", "Act four. The storm of twenty twenty-six.",
    "$120", "oil at its peak", ["War in West Asia", "Rupee record lows", "Fertiliser bill"], S_STORM, [
   ("At the end of February, a war involving Iran broke out in West Asia.", FX(type="title", kicker="28 February 2026", text="War in West Asia")),
   ("Oil prices jumped, at one point to close to a hundred and twenty dollars a barrel.", FX(type="number", value=120, prefix="$", label="oil at its peak, close to", sub="per barrel • 2026", kicker="Oil")),
   ("India imports more than eighty-five per cent of its crude, and about half of it comes through the Strait of Hormuz.", FX(type="ring", value=85, suffix="%", label="of India's crude oil is imported", sub="about half via Hormuz", kicker="Exposure")),
   ("Every rise in oil meant more dollars leaving India each month.", "rbi_sg5"),
   ("The rupee slid to one record low after another.", "rbi_sg3"),
   ("By late May, it was close to ninety-seven to the dollar.", FX(type="number", value=96.96, dec=2, prefix="Rs ", label="per US dollar, the record low", sub="May 2026", kicker="Rupee")),
   ("Some compared it with the summer of twenty thirteen.", FX(type="versus", title="Rupee record lows", left=["68.85", "2013"], right=["96.96", "2026"], note="Rupees per US dollar")),
   ("The war also pushed up the price of fertiliser and gas, which India buys in large amounts from the Gulf.", ("f_shock", 20)),
   ("The government had to find twenty-one thousand eight hundred crore rupees more for fertiliser subsidies.", FX(type="number", value=21800, prefix="Rs ", suffix=" CR", label="extra for fertiliser subsidies", sub="Supplementary Demands for Grants, 2026-27", kicker="Cost")),
   ("The old question came back: was India fragile again?", FX(type="title", kicker="The old fear", text="Fragile again?")),
   ("This time, the answer was different, and the reason was the cushion.", "rbi_sg4"),
   ("In Parliament, the Finance Minister explained why the government needed more money in the middle of the year.", ("f_shock", 0)),
 ]),
 film("Lok Sabha, New Delhi", "The fertiliser bill", "Finance Minister Nirmala Sitharaman on the extra spending the war made necessary.", "f_shock", 0, 52.2,
      "In this official video, Finance Minister Nirmala Sitharaman tells the Lok Sabha that twenty-one thousand eight hundred crore rupees more is needed for fertilisers because prices are going up, and that the government made sure stocks are adequate so farmers do not face a shortage this rabi season.",
      S_STORM, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "Mumbai", "A hundred and thirty-three billion dollars", "Act five. A hundred and thirty-three billion dollars.",
    "$133 BN", "from Indians abroad", ["The June package", "A record cushion", "Growth held"], S_TURN, [
   ("In early June, Reserve Bank Governor Sanjay Malhotra announced a package to pull foreign money in.", "rbi_sg1"),
   ("Its centrepiece was the tool used in twenty thirteen: a special swap window for dollar deposits from Indians abroad.", FX(type="title", kicker="From 8 June 2026", text="The NRI dollar window, again")),
   ("This time, the Reserve Bank bore the cost of protecting those deposits against currency swings.", "rbi_slbc"),
   ("Market estimates were far lower than what actually came.", "rbi_sg3"),
   ("By the time the deposit window closed, Indians abroad had put in nearly one hundred and thirty-three billion dollars.", FX(type="versus", title="NRI dollar windows", left=["$34B", "2013"], right=["$133B", "2026"], note="2026: FCNR(B) deposits • RBI")),
   ("Counting borrowings by companies and banks, the total crossed one hundred and forty-three billion dollars.", FX(type="number", value=143.5, dec=1, prefix="$", suffix=" BN", label="inflows through the 2026 swap facility", sub="as of 18 September 2026 • RBI", kicker="Total")),
   ("In the first week of September, India's reserves hit an all-time high of nearly seven hundred and eighty-six billion dollars.", FX(type="number", value=785.7, dec=1, prefix="$", suffix=" BN", label="forex reserves, all-time high", sub="week ended 4 September 2026", kicker="Record")),
   ("The rupee came off its lows, and closed at ninety-three to the dollar on Christmas Eve.", FX(type="number", value=93.00, dec=2, prefix="Rs ", label="per US dollar", sub="close, 24 December 2026", kicker="Now")),
   ("The gap with the world stayed manageable, at two per cent of GDP in the July to September quarter.", FX(type="versus", title="Current account deficit, share of GDP", left=["4.8%", "2012-13"], right=["2.0%", "Q2 2026-27"], note="RBI")),
   ("And through it all, growth held up.", "mg_bse"),
   ("The Reserve Bank now expects the economy to grow seven and a half per cent this financial year.", FX(type="number", value=7.5, dec=1, suffix="%", label="RBI's growth forecast for 2026-27", sub="raised from 7.1% • 4 December 2026", kicker="Outlook")),
   ("Foreign leaders noticed, the minister told Parliament.", ("f_world", 0)),
 ]),
 film("Lok Sabha, New Delhi", "Weathering the storm", "External Affairs Minister S Jaishankar on what foreign leaders told the Prime Minister.", "f_world", 0, 64.5,
      "In this official video, External Affairs Minister S Jaishankar tells the Lok Sabha that the leaders and business heads the Prime Minister met showed enormous interest in India's development, noted the seven point nine per cent growth rate, the fall in poverty and India's ability to weather the storms, and see India as a very important option.",
      S_TURN, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "New Delhi", "Top five? The honest maths", "Act six. Top five? The honest maths.",
    "#4 IN 2027", "IMF projection", ["Dollars or purchasing power", "Fastest growth", "The critics' numbers"], S_RANK, [
   ("So, is India really a top-five economy?", FX(type="title", kicker="The claim", text="Top five?")),
   ("The answer depends on how you count.", "pib_bg"),
   ("A year ago, the government's year-end review said India had overtaken Japan to become fourth, at about four point one eight trillion dollars.", FX(type="number", value=4.18, dec=2, prefix="$", suffix=" TN", label="India's GDP in the government's estimate", sub="year-end review, December 2025 • 4th largest", kicker="Government")),
   ("The International Monetary Fund counts in dollars at market rates, so a weaker rupee shrinks India's economy on paper.", FX(type="title", kicker="IMF, October 2026", text="Measured in dollars")),
   ("Its latest outlook puts India sixth this year, at about four point zero six trillion dollars, just behind Japan and Britain.", FX(type="title", kicker="IMF, 2026 • US$ trillion", text="4 Japan 4.34 • 5 UK 4.27 • 6 India 4.06")),
   ("But the same outlook has India passing both of them next year, to become fourth.", FX(type="number", value=4, prefix="#", label="India's projected rank in 2027", sub="IMF • about $4.52 trillion", kicker="Next year")),
   ("Measured by what money buys at home, India is already the world's third-largest economy.", FX(type="number", value=3, prefix="#", label="India's rank by purchasing power", sub="IMF, 2026", kicker="PPP")),
   ("On growth, India is the fastest of the big economies, at about seven per cent, against under one per cent for Japan.", FX(type="versus", title="Growth, 2026", left=["7.0%", "INDIA"], right=["0.7%", "JAPAN"], note="IMF projections • UK 1.3%")),
   ("Critics point to other numbers.", FX(type="title", kicker="The other side", text="Rupee • Prices • Income")),
   ("Retail inflation rose to six point one seven per cent in November, above the Reserve Bank's upper limit, with food prices up nine per cent.", FX(type="number", value=6.17, dec=2, suffix="%", label="retail inflation, November 2026", sub="food 9.04% • upper limit 6%", kicker="Prices")),
   ("The Reserve Bank has raised its policy rate to six per cent to fight it.", FX(type="number", value=6, suffix="%", label="repo rate after the latest hike", sub="4 December 2026 • up half a point", kicker="Rates")),
   ("And income per person, about two thousand seven hundred and fifty dollars, is still a small fraction of Japan's.", FX(type="number", value=2750, prefix="$", label="GDP per person, India", sub="IMF 2026 • Japan about $35,400", kicker="Per person")),
   ("In Parliament, opposition members asked why the rupee is where it is.", ("f_fastest", 0)),
   ("The Finance Minister answered on growth, and on food prices.", ("f_fastest", 6)),
 ]),
 film("Lok Sabha, New Delhi", "Growth and prices", "Finance Minister Nirmala Sitharaman on growth and food inflation.", "f_fastest", 0, 40.5,
      "In this official video, Finance Minister Nirmala Sitharaman tells the Lok Sabha that India is now one of the biggest economies growing at the fastest rate, that when food inflation rises the government acts quickly, selling Bharat dal, atta and rice at affordable prices, and that results come with a lag.",
      S_RANK, tag="IN THEIR OWN WORDS"),
 ch("INDIA", "Your home", "What it means for you", "Act seven. What it means for you.",
    "Rs 93", "for one dollar", ["Your rupee", "Your loan", "What to watch"], S_YOU, [
   ("For a family, the Fragile Five story is not about rankings; it is about prices, jobs and loans.", "mg_people"),
   ("A weaker rupee makes imported things dearer, from fuel and phones to fees at a foreign university.", FX(type="number", value=93, prefix="Rs ", label="what one US dollar costs today", sub="about Rs 68.85 at the 2013 low", kicker="Your rupee")),
   ("Higher interest rates mean dearer loans, and new borrowers feel it first.", "rbi_slbc"),
   ("For Indians working abroad, the same rupee means every dollar sent home is worth more.", FX(type="title", kicker="The flip side", text="More rupees for every dollar sent home")),
   ("And the new trade deals aim to open bigger markets for Indian textiles, leather, shoes and farm goods.", "eu_family"),
   ("The real difference from twenty thirteen is the cushion, and a smaller gap with the world.", FX(type="title", kicker="The difference", text="A bigger cushion, a smaller gap")),
   ("Watch three numbers in the weeks ahead.", FX(type="title", kicker="What to watch", text="Growth • Inflation • Rupee")),
   ("The first official estimate of this year's growth is due in early January.", "mg_79"),
   ("The Union Budget follows on the first of February, and the Reserve Bank reviews rates again that month.", FX(type="timeline", title="Coming up", items=[["Early Jan", "Growth estimate"], ["1 Feb", "Budget"], ["Feb", "RBI review"], ["2027", "IMF ranking"]], active=1)),
   ("If inflation cools and the rupee holds, the case that India has left the Fragile Five for good gets stronger.", "rbi_sg1"),
   ("Thirteen years ago, sixty-eight to the dollar was a crisis.", FX(type="versus", title="Rupees per US dollar", left=["68.85", "2013"], right=["93.00", "TODAY"], note="Then a crisis • now a cushion")),
   ("Today the rupee is weaker still, yet the economy grows at nearly eight per cent and the world is signing deals with it.", "pm_shake"),
   ("The minister summed up how the government sees India's place in the world now.", ("f_terms", 0)),
 ]),
 film("Lok Sabha, New Delhi", "On our terms", "External Affairs Minister S Jaishankar's closing words to the Lok Sabha.", "f_terms", 0, 56.8,
      "In this official video, External Affairs Minister S Jaishankar tells the Lok Sabha that India engaged with Central Europe, North America, the world's largest economy and the European Union on its own terms, that it did not choose between partners or dilute its autonomy, and that this is what a confident, self-reliant and ambitious nation does.",
      S_YOU, tag="IN THEIR OWN WORDS"),
]

if __name__ == "__main__":
    d = feature(7, "fragile_five", "Fragile Five to top five: how strong is India's economy?", "VNN Special",
                "In twenty thirteen, the rupee lost almost four per cent in a single day, and India was named one of the five economies most likely to break. In twenty twenty-six, a war pushed oil towards a hundred and twenty dollars and the rupee to its weakest ever, and India still grew at seven point nine per cent. In this VNN Special: how India left the Fragile Five, how it survived the oil shock, and the honest maths behind the top-five claim.",
                CH, MEDIA, youtube={
                    'title': "Fragile Five to Top Five Explained: How Strong Is India's Economy? Rupee, Forex, GDP | VNN Special",
                    'hook': 'FRAGILE FIVE TO TOP FIVE?', 'hook2': 'RUPEE 68 TO 93, YET 7.9%',
                    'first': "Jaishankar told Parliament India has moved 'from the Fragile Five to the Top Five'. We check the claim: the 2013 taper tantrum, how India built a $700 billion forex cushion, the 2026 oil shock and the $133 billion NRI deposit window, the IMF ranking, and what the rupee at 93 means for you.",
                    'tags': ['Fragile Five', 'Fragile Five to Top Five', 'Jaishankar Fragile Five', 'Indian economy 2026', 'India GDP 7.9%', 'rupee record low', 'rupee vs dollar', 'India forex reserves', 'FCNR swap 2026', 'taper tantrum 2013', 'India fourth largest economy', 'IMF India ranking', 'India Japan GDP', 'RBI repo rate 6%', 'inflation 6.17%', 'India EU FTA', 'Indian economy explained'],
                    'hashtags': ['#FragileFive', '#IndianEconomy', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (26 Dec 2026): CNN-News18 'The World Treats You Differently: Jaishankar On India's Rise From Fragile Five Economy' 14.95M/4 d; The Deshbhakt 'Who Really Benefits From India's Massive Trade Deals With US & EU?' 1.84M/6 d; Aman Sharma '$1 Trillion Race' 541K/2 d; Hype By Neharika 'Modi or Manmohan: Who handled economy better?' 407K/4 d; ANI, Capital TV, New Indian Express, Republic 'Fragile Five to Top Five' clips",
                })
    d["feature"].update(made="26 Dec 2026", facts_as_of="26 Dec 2026 (Jaishankar statements 21-22 Dec 2026; RBI reserves week to 18 Dec 2026; rupee close 24 Dec 2026; CPI Nov 2026; RBI MPC 4 Dec 2026; IMF WEO Oct 2026)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "7_fragile_five.json"), "w"), ensure_ascii=False, indent=1)
