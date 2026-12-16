"""VNN Special 3 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: the India-US interim trade agreement, signed in Miami on the sidelines of the G20 (14 Dec 2026 US time; 15 Dec IST):
Commerce Minister Piyush Goyal and USTR Jamieson Greer signed the joint statement on the "substantial conclusion" of the
Interim Bilateral Trade Agreement with PM Modi and President Trump present. Arc: the moment in Miami (White House film, Trump
speaking) -> fifty per cent (Mission 500, Feb 2025; 26%/10% baseline Apr 2025; 25% from 7 Aug 2025; +25% Russian-oil duty from
27 Aug 2025) -> the year the rules changed (framework 6-7 Feb 2026, 18%, oil duty withdrawn; US Supreme Court on IEEPA 20 Feb;
Section 122 10% surcharge 24 Feb-23 Jul; Section 301 duty from 24 Jul; 3 Dec notice: up to 25%, 17% with a deal) -> what India
gets (17%; 1,850+ categories exempt ~$16 bn; ~$30 bn labour-intensive exports; textiles ~$10 bn; smartphones and generic
medicines zero; auto/aircraft parts) -> the red lines (GM food, cereals, millets, maize, soybean, poultry, dairy kept out;
apples by quota) -> the people (zero duty for spices, tea, coffee, fruit; marine products; trade figures; India's intent to buy
~$500 bn of US goods in five years) -> not signed yet (legal text, domestic procedures, Section 301 process; objections: Congress,
GTRI; Mission 500 by 2030; Canada and EU deals). Facts as of 16 Dec 2026.

Slot 3 replaces Special 3 'GST 2.0' (made 2 Dec 2026, off air since ~10 Dec; the lowest slot whose Special is off air).

Trend signal (16 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): Narendra Modi 'India-US Bilateral Trade
Agreement signed in Miami' 2.31M/1 d (+ live 285K/1 d); ANI 'Trump pulls PM Modi by arm … G20' 2.79M/1 d; Firstpost G20 viral
moments 1.24M/1 d; Ankit Inspires India 'India-US Trade Deal Signed' 848K/18 h; The Chanakya Dialogues '$500 Billion Pact'
674K/18 h; Sushant Sinha 'India US Trade Deal Explained' 556K/22 h; Apni Pathshala 483K/1 d; IndiaTV live 594K/18 h; Palki
Sharma 329K/13 h; StudyIQ 235K/23 h (≈ 10M on the deal and Miami in a day). X trending India: #IndiaUSTradeDeal (top trend 15-16 Dec).

Voices (owners' own uploads on X, watched on contact sheets, speech transcribed with faster-whisper):
 - The White House – Rapid Response 47 (X) 14 Dec 2026: signing film, President Trump speaking (47 s).
 - Narendra Modi (X) 16 Dec 2026: G20 Miami highlights film – the PM on the deal (Hindi, burnt-in English subtitles) 16-46 s.
 - Piyush Goyal (X) 15 Dec 2026: Miami briefing clips – labour-intensive sectors (72 s), farm red lines (0-64 s), zero-duty farm exports (39 s).
No agency/outlet clip used (ANI, DD News, PTI clips of the same events are banned, rule 'NEVER another outlet's video').
No stock shots: official photos/videos and VNN graphics only."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/amplify_video/{}"
WH = "The White House (X) • File video"
NMV = "Narendra Modi (X) • File video"
NMP = "Narendra Modi (X) • File photo"
PGV = "Piyush Goyal (X) • File video"
PIBG = "PIB India (X) • Infographic"
MEA = "MEA India (X) • File photo"
MEDIA = {
    # --- films / official video ---
    # White House Rapid Response 47 (X) 14 Dec 2026 (47 s, 1280x720): 0-12 Goyal and Greer sign at the 'INDIA' / 'UNITED STATES'
    # desks with Modi and Trump standing behind; 0-8 Trump: 'one of the biggest trade deals ever made … at least 500 billion';
    # 24-30 they stand; 30-36 documents held up, applause; 37-45 handshakes (Goyal-Trump, Modi-Greer).
    "sign": {"image": V.format("2132585471804923904/vid/avc1/1280x720/VnaQY31SLY_dGQ6k.mp4"), "credit": WH},
    # Narendra Modi (X) 16 Dec 2026 'Productive G20 Summit in Miami … highlights' (105.6 s, 1920x1080, Hindi, English subtitles):
    # 0 Doral exterior, 1 Trump 'The Prime Minister is a great man', 12-15 Modi and Trump at the G20 backdrop ('one of the biggest
    # trade deals'), 16 documents held up, 18-33 the PM: 'a very powerful deal for India's bright future … India's farmers,
    # fishermen, workers, youth and startups … guarantee of many new opportunities', 33-40 delegations, 41-45 G20 Miami sign,
    # 49 leaders walking, 53 summit hall, 55 the PM speaking at the summit table.
    "g20": {"image": V.format("2132960606705885184/vid/avc1/1920x1080/JUhnwgDbmqKyYQL3.mp4"), "credit": NMV},
    # Piyush Goyal (X) 15 Dec 2026, Miami briefing (1920x1080, Goyal at a desk with the Indian flag, name plate):
    "pg_msme": {"image": V.format("2132674035159072768/vid/avc1/1920x1080/1oTnEyJBM2MpPUvT.mp4"), "credit": PGV},   # 71.6 s, labour-intensive sectors, ~$30 bn
    "pg_farm": {"image": V.format("2132669776640262144/vid/avc1/1920x1080/Z-cZ8DdeChPwh001.mp4"), "credit": PGV},   # 132.8 s, GM food, cereals, millets, maize, soybean kept out
    "pg_zero": {"image": V.format("2132682330670260224/vid/avc1/1920x1080/98yUtbdvkBjbLT5W.mp4"), "credit": PGV},   # 38.9 s, spices, tea, coffee, fruit zero duty
    "pg_nocomp": {"image": V.format("2132669672185364480/vid/avc1/1920x1080/9oXZjs_5xSmuQ_1J.mp4"), "credit": PGV}, # 85.3 s, 'no compromise whatsoever'
    "pg_apple": {"image": V.format("2132682733415804928/vid/avc1/1920x1080/9cigWa8xAm6JLsEB.mp4"), "credit": PGV},  # 128.6 s, apples by quota
    "pg_marine": {"image": V.format("2132682780350066688/vid/avc1/1920x1080/br-pSeX3Yilry0yJ.mp4"), "credit": PGV}, # 33.2 s, marine exports
    "pg_offers": {"image": V.format("2132682244884176897/vid/avc1/1920x1080/4smMsKtIKD1h4gXx.mp4"), "credit": PGV}, # 113.8 s, Make in India, energy, $500 bn
    # Piyush Goyal (X) 14 Dec 2026 (54 s): the delegations at the signing desks – wide 0-12, Goyal, Modi, Trump, Greer 15-50.
    "group": {"image": V.format("2132594064424067072/vid/avc1/1920x1080/XhS8tFhp03LBYkVA.mp4"), "credit": PGV},
    # --- photos ---
    # Narendra Modi (X) 14 Dec 2026 (post on the conclusion of the BTA): documents held up; handshake; laughter; close handshake
    "nm_docs": {"image": X.format("HZiFhkHaUAA5EtP"), "credit": NMP},
    "nm_shake": {"image": X.format("HZiFi1ybsAAL1u5"), "credit": NMP},
    "nm_laugh": {"image": X.format("HZiFkTFbwAAqs0r"), "credit": NMP},
    "nm_close": {"image": X.format("HZiFl-vbwAAvnaC"), "credit": NMP},
    # MEA India (X) 15 Dec 2026: the PM waves from the aircraft door in Miami, leaving for Brussels
    "depart": {"image": X.format("HZnasmrWQAAd_HO"), "credit": MEA},
    # PIB India (X) 14-16 Dec 2026 infographics on the agreement (portrait; shown fitted, never cropped)
    "pib_500": {"image": X.format("HZiG4XlaQAAr8kF"), "credit": PIBG, "textimg": True},
    "pib_agri": {"image": X.format("HZjrWYRaoAAXcBK"), "credit": PIBG, "textimg": True},
    "pib_tex": {"image": X.format("HZjtb4ObsAAox4Y"), "credit": PIBG, "textimg": True},
    "pib_win": {"image": X.format("HZjtbQjbsAE8KHU"), "credit": PIBG, "textimg": True},
    "pib_gems": {"image": X.format("HZkZniXaAAIyWK6"), "credit": PIBG, "textimg": True},
    "pib_pharma": {"image": X.format("HZkZoAdbMAAiPqr"), "credit": PIBG, "textimg": True},
    "pib_shield": {"image": X.format("HZjrVw6aMAAOa67"), "credit": PIBG, "textimg": True},
    "pib_back": {"image": X.format("HZol-F0a4AAgVRw"), "credit": "PIB India (X) • Backgrounder", "textimg": True},
    "pib_chart": {"image": X.format("HZf_eDyakAAVpIE"), "credit": "PIB India (X) • Chart", "textimg": True},
}

def FX(**k): return {"fx": k}

S_MIAMI = ("PIB 15 Dec 2026, Ministry of Commerce & Industry, 'India-United States Interim Bilateral Trade Agreement' (substantial "
           "conclusion; USD 500 billion bilateral trade by 2030) ; Narendra Modi (X) 14 Dec 2026 ('Welcomed the successful conclusion "
           "of negotiations on the India-US Bilateral Trade Agreement … New opportunities for our farmers and fishermen') ; The White "
           "House – Rapid Response 47 (X) 14 Dec 2026 (signing video; President Trump: 'one of the biggest trade deals ever made') ; "
           "USTR (X) 14 Dec 2026 ; Navhind Times / PTI 16 Dec 2026 (Goyal and Greer signed a joint statement during the Modi-Trump "
           "meeting at the G20 summit in Miami) ; Deccan Herald / PTI 15 Dec 2026 ; "
           "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349658 ; https://x.com/narendramodi/status/2132601409166348567 ; "
           "https://x.com/RapidResponse47/status/2132585629418500143 ; https://navhindtimes.in/national-news/india-us-seal-interim-trade-deal/ ; "
           "https://www.deccanherald.com/india/pm-modi-trump-sign-landmark-india-us-trade-deal-4254436")
S_FIFTY = ("Business Standard 15 Dec 2026 'From penalties to proposed 17% rate, a timeline of US tariffs on India' (13 Feb 2025 talks "
           "launched, USD 500 bn by 2030; 2 Apr 2025 26% announced, 10% baseline from 5 Apr; 31 Jul 2025 25% from 7 Aug; 6 Aug 2025 "
           "order, extra 25% over Russian oil from 27 Aug = 50%) ; Business Today 15 Dec 2026 timeline (same dates; India cited energy "
           "security and national interests) ; India-US Joint Statement 13 Feb 2025 ('Mission 500') ; "
           "https://www.business-standard.com/economy/news/from-penalties-to-proposed-17-rate-a-timeline-of-us-tariffs-on-india-126121500208_1.html ; "
           "https://www.businesstoday.in/latest/economy/story/from-50-tariffs-to-proposed-17-duty-a-timeline-of-india-us-trade-tensions-and-negotiations-573354-2026-12-15")
S_RULES = ("Business Standard 15 Dec 2026 timeline (6-7 Feb 2026 framework: 25% to 18%, Russia-linked 25% withdrawn from 7 Feb; 20 Feb "
           "Supreme Court: IEEPA does not authorise tariffs; 24 Feb Section 122 10% surcharge for 150 days to 23 Jul; Section 301 "
           "framework from 24 Jul per NITI Aayog; 3 Dec 2026 Federal Register notice: up to 25%, could drop to 17% with a reciprocal "
           "agreement) ; Business Today 15 Dec 2026 (same) ; newsonair 7-8 Feb 2026 (Goyal: 50% reduced to 18%) ; newsonair 21 Feb 2026 "
           "(White House: temporary 10% after the Supreme Court ruling) ; Narendra Modi (X) 7 Feb 2026 ('Great news for India and USA!') ; "
           "IANS 13 Dec 2026 (USTR chief negotiator Brendan Lynch in New Delhi 30 Nov-2 Dec) ; "
           "https://www.newsonair.gov.in/india-us-trade-deal-cuts-tariff-on-indian-exports-to-18-piyush-goyal ; "
           "https://www.newsonair.gov.in/white-house-says-india-to-face-temporary-10-per-cent-tariff-after-new-us-order ; "
           "https://x.com/narendramodi/status/2019963857444495544 ; https://investmentguruindia.com/newsdetail/trump-says-india-trade-deal-going-fine-532545")
S_GAINS = ("PIB 15 Dec 2026 release 2349658 (about USD 30 bn of labour-intensive exports – textiles, leather, gems and jewellery, toys – "
           "get advantageous tariffs; textiles improved access for about USD 10 bn; preferential tariff-rate quota for auto parts under "
           "Section 232; some Section 232 tariffs on aircraft parts removed; generic drugs tariff-free) ; Business Standard + Business "
           "Today 15 Dec 2026 (17% on eligible goods; more than 1,850 product categories, about USD 16 bn of exports, exempt) ; Business "
           "Today 15 Dec 2026 + ETV Bharat 15 Dec 2026 (Goyal: smartphones continue zero duty) ; ANI 15 Dec 2026 (zero additional duty on "
           "smartphones, gems and jewellery, auto parts, aeroplane parts, generic pharmaceuticals) ; PIB India (X) 15 Dec 2026 infographics "
           "(generic pharma USD 14 bn at 0% additional duty; textiles USD 111 bn US market) ; Piyush Goyal (X) 15 Dec 2026 videos ; "
           "https://www.businesstoday.in/latest/economy/story/india-us-trade-deal-no-compromise-whatsoever-on-farmers-msmes-says-piyush-goyal-573255-2026-12-15 ; "
           "https://www.etvbharat.com/en/business/commerce-and-industry-minister-piyush-goyal-on-india-us-interim-trade-deal-enn26121501932 ; "
           "https://www.aninews.in/news/world/us/win-win-for-both-countries-sensitive-products-kept-out-piyush-goyal-hails-bta-with-us16020261215100353/ ; "
           "https://x.com/PIB_India/status/2132765209282703376 ; https://x.com/PiyushGoyal/status/2132675184280969371")
S_FARM = ("Piyush Goyal (X) 15 Dec 2026 ('NO entry for GM Food Products … cereals … millets … corn/maize … soyabean … poultry'; "
          "'Dairy is not on the table'; apples: minimum import price Rs 50 a kilo, landed benchmark Rs 75, concessional quota for US "
          "apples at about Rs 105) ; PIB 15 Dec 2026 (India protects dairy, meat, poultry, maize) ; PIB India (X) 15 Dec 2026 "
          "('India's agricultural interests, firmly safeguarded' – dairy, meat and poultry, maize and cereals, GM foods, fuel ethanol, "
          "tobacco) ; Tribune / ANI 15 Dec 2026 (GM food products kept outside the scope) ; Oneindia 15 Dec 2026 (no dairy concession in "
          "any of the ten FTAs) ; Awaz The Voice / PTI 15 Dec 2026 (calibrated concessional quota for US apples) ; "
          "https://x.com/PiyushGoyal/status/2132673913302008124 ; https://x.com/PiyushGoyal/status/2132684641555689517 ; "
          "https://x.com/PIB_India/status/2132713828865728940 ; https://www.tribuneindia.com/news/usa-news/win-win-for-both-countries-sensitive-products-kept-out-piyush-goyal-hails-bta-with-us ; "
          "https://www.awazthevoice.in/business-news/india-us-deal-cuts-export-tariffs-protects-farm-sector-goyal-72544.html")
S_PEOPLE = ("Piyush Goyal (X) 15 Dec 2026 (zero-duty access for bananas, spices, tea, coffee, citrus fruits; comparatively advantageous "
            "duties for marine exports) ; Awaz The Voice / PTI 15 Dec 2026 (spices, tea, coffee and fruits zero duty) ; PIB 15 Dec 2026 "
            "(US merchandise trade with India USD 149 bn in 2025, goods and services nearly USD 250 bn; marine products, basmati, spices, "
            "tea, coffee; India intends to buy about USD 500 bn of US products over five years – energy, aircraft, GPUs – subject to "
            "availability and commercial terms) ; Particle 15 Dec 2026 (USD 500 bn of US goods over five years) ; N Chandrababu Naidu (X) "
            "15 Dec 2026 (shrimp duty advantage) ; PIB India (X) 14 Dec 2026 chart + newsdrum 14 Dec 2026 (November 2026 merchandise "
            "exports USD 42.08 bn vs 37.85 bn) ; https://x.com/PiyushGoyal/status/2132684614561055011 ; "
            "https://x.com/PiyushGoyal/status/2132684666599879041 ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349658 ; "
            "https://particle.news/story/india-and-us-announce-substantial-conclusion-to-interim-trade-deal-at-miami-g20 ; "
            "https://x.com/ncbn/status/2132716222831792235")
S_NEXT = ("PIB 15 Dec 2026 (effective only after the final text is signed and domestic legal procedures are complete) ; Business "
          "Standard 15 Dec 2026 (both countries must complete domestic procedures; related: Jairam Ramesh says the deal is opaque and "
          "favours the US; GTRI flags concerns over tariffs and import commitments) ; NewsBytes 15 Dec 2026 (legal text still being "
          "negotiated; formal signing could take 2-3 months) ; The Wire 2026 (GTRI on the five-year purchase commitment) ; Tribune 2026 "
          "(Jairam Ramesh: joint statement tilts towards Washington) ; Piyush Goyal (X) 15 Dec 2026 ('NO COMPROMISE on our national "
          "interests'; '10 agreements in 4.5 years, opening doors to a $60 trillion potential market … before 2014 … $10 trillion') ; "
          "MEA India (X) 15-16 Dec 2026 (PM emplaned for Brussels) ; EU Alive + The Federal Dec 2026 (EU-India FTA to be signed in "
          "Brussels with the PM) ; https://www.newsbytesapp.com/news/world/pm-modi-trump-to-hold-g20-bilateral/story ; "
          "https://thewire.in/trade/gtri-india-us-trade-deal-trump-smaller-economies-extracted-malaysia-smaller-economies ; "
          "https://www.tribuneindia.com/news/india/namaste-trump-has-scored-over-howdy-modi-congress-on-india-us-trade-pact/ ; "
          "https://x.com/PiyushGoyal/status/2132668709538037892 ; https://eualive.net/eu-and-india-to-sign-free-trade-agreement-in-brussels-on-wednesday/ ; "
          "https://x.com/MEAIndia/status/2132985446854746467")

CH = [
 ch("WORLD", "Miami, United States", "Two signatures in Miami", "Act one. Two signatures in Miami.",
    "17%", "proposed US tariff", ["Signed at the G20", "Goyal and Greer", "Modi and Trump watch"], S_MIAMI, [
   ("Picture a gold G20 crest on a wall in Miami, two flags on either side, and two small desks marked India and United States.", ("sign", 0)),
   ("At one desk sits Commerce Minister Piyush Goyal, and at the other, the United States Trade Representative, Jamieson Greer.", ("sign", 14)),
   ("Standing behind them are Prime Minister Narendra Modi and President Donald Trump.", "nm_docs"),
   ("They sign a joint statement: India and the United States have substantially concluded an interim trade agreement.", FX(type="title", kicker="G20 Summit, Miami", text="Deal concluded")),
   ("It is the first part of a larger trade pact the two countries have been negotiating since twenty twenty-five.", ("group", 15)),
   ("Under it, America proposes a tariff of seventeen per cent on eligible Indian goods.", FX(type="number", value=17, suffix="%", label="proposed US tariff on eligible Indian goods", sub="interim India-US trade agreement", kicker="The headline")),
   ("Last year, the same goods were hit with up to fifty per cent.", FX(type="versus", title="US tariff on Indian goods", left=["50%", "AUGUST 2025"], right=["17%", "THE MIAMI DEAL"], note="proposed rate on eligible goods")),
   ("The two leaders shake hands, and then they laugh.", "nm_shake"),
   ("The Prime Minister wrote that the deal opens new opportunities for farmers and fishermen, and new markets for small businesses.", FX(type="quote", text="New opportunities for our farmers and fishermen. New markets for our MSMEs.", name="Narendra Modi", role="Prime Minister • Miami, G20", photo=X.format("HZiFkTFbwAAqs0r"))),
   ("Both governments set one big target: five hundred billion dollars of two-way trade by twenty thirty.", FX(type="number", value=500, prefix="$", suffix=" BN", label="India-US trade target by 2030", sub="Ministry of Commerce and Industry • PIB", kicker="The target")),
   ("For India's exporters, from weavers in Tiruppur to shrimp farmers in Andhra Pradesh, this is a number that decides orders and jobs.", "pib_win"),
   ("So how did India go from fifty per cent to seventeen, and what did it give in return?", "nm_laugh"),
   ("First, the moment itself, as the White House filmed it.", ("sign", 30)),
 ]),
 film("Miami, United States", "The signing", "The White House's own film of the India-US signing in Miami.", "sign", 0, 46,
      "This official White House video shows the India-US trade agreement being signed in Miami.",
      S_MIAMI, tag="OFFICIAL FILM", speaker={"name": "Donald Trump", "role": "President of the United States • Miami"}),
 ch("WORLD", "Washington and New Delhi", "Fifty per cent", "Act two. Fifty per cent.",
    "50%", "the 2025 peak", ["Mission 500, 2025", "Twenty-five plus twenty-five", "Energy security"], S_FIFTY, [
   ("The story begins at the White House in February twenty twenty-five.", FX(type="title", kicker="February 2025", text="Mission 500")),
   ("There, the two leaders launched talks on a trade agreement, with that goal of five hundred billion dollars.", FX(type="number", value=500, prefix="$", suffix=" BN", label="Mission 500: two-way trade by 2030", sub="set in February 2025", kicker="The goal")),
   ("Then came the tariff storm.", FX(type="title", kicker="April 2025", text="The tariff storm")),
   ("In April, America announced reciprocal tariffs on almost every country, and India's rate was set at twenty-six per cent.", FX(type="number", value=26, suffix="%", label="reciprocal rate announced for India", sub="2 April 2025 • higher rate paused, 10% baseline applied", kicker="Round one")),
   ("That higher rate was paused, and a ten per cent baseline applied instead.", FX(type="versus", title="April 2025", left=["26%", "ANNOUNCED"], right=["10%", "APPLIED"], note="baseline tariff from 5 April 2025")),
   ("At the end of July, Washington announced twenty-five per cent on Indian goods, from the seventh of August.", FX(type="number", value=25, suffix="%", label="US tariff on Indian goods", sub="from 7 August 2025", kicker="Round two")),
   ("A week later came another twenty-five per cent, this time over India's purchases of Russian oil.", FX(type="number", value=25, prefix="+", suffix="%", label="extra duty over Russian oil", sub="from 27 August 2025", kicker="Round three")),
   ("Shrimp, garments, carpets and jewellery were among the hardest hit, because America buys so much of them.", "pib_shield"),
   ("From the twenty-seventh of August, many Indian goods faced fifty per cent, among the steepest rates America charged anyone.", FX(type="timeline", title="How the tariff climbed", items=[["Apr 2025", "10% baseline"], ["7 Aug 2025", "25%"], ["27 Aug 2025", "50%"]], active=2)),
   ("India said its oil purchases were about energy security and the needs of one point four billion people.", FX(type="title", kicker="India's stand", text="Energy security")),
   ("India chose to keep negotiating rather than hit back with tariffs of its own.", ("group", 8)),
   ("For a garment maker, a fifty per cent duty can mean a shirt that costs a hundred dollars at the border now costs a hundred and fifty.", FX(type="versus", title="A $100 shirt at the US border", left=["$100", "BEFORE"], right=["$150", "AT 50%"], note="illustration of a 50% duty")),
   ("Yet the talks never stopped.", "pib_back"),
   ("And early this year, the first breakthrough came.", FX(type="title", kicker="The turn", text="A framework")),
 ]),
 ch("WORLD", "Washington", "The year the rules changed", "Act three. The year the rules changed.",
    "18% → 17%", "the falling rate", ["Framework in February", "Court strikes down tariffs", "Section 301"], S_RULES, [
   ("In February, India and America agreed on a framework for an interim deal.", FX(type="title", kicker="February 2026", text="The framework")),
   ("The Russian oil duty was withdrawn, and the reciprocal rate was to fall from twenty-five to eighteen per cent.", FX(type="versus", title="The February framework", left=["50%", "BEFORE"], right=["18%", "AGREED"], note="Russian oil duty withdrawn from 7 February 2026")),
   ("Prime Minister Modi called it great news for India and America.", FX(type="quote", text="Great news for India and USA!", name="Narendra Modi", role="Prime Minister • February 2026", photo=X.format("HZiFkTFbwAAqs0r"))),
   ("Then, two weeks later, America's own Supreme Court changed the game.", FX(type="title", kicker="20 February 2026", text="The court rules")),
   ("It ruled that the emergency law behind the reciprocal tariffs did not allow the President to impose them.", FX(type="title", kicker="US Supreme Court", text="Tariffs struck down")),
   ("Washington switched to other trade laws: first a temporary ten per cent surcharge for one hundred and fifty days.", FX(type="number", value=150, suffix=" DAYS", label="temporary 10% import surcharge", sub="Section 122 • 24 February to 23 July 2026", kicker="Plan B")),
   ("From the twenty-fourth of July, a ten per cent duty under another law, Section three hundred and one.", FX(type="number", value=10, suffix="%", label="US duty on most Indian goods", sub="Section 301 • from 24 July 2026", kicker="Plan C")),
   ("Then, on the third of December, came a warning.", FX(type="title", kicker="3 December 2026", text="A warning")),
   ("The American trade office proposed new duties of up to twenty-five per cent on Indian products.", FX(type="number", value=25, suffix="%", label="proposed new US duty", sub="Section 301 notice, 3 December 2026", kicker="The threat")),
   ("But the same notice said the rate could drop to seventeen per cent if India reached an agreement.", FX(type="versus", title="The choice on the table", left=["25%", "NO DEAL"], right=["17%", "WITH A DEAL"], note="US trade office notice, 3 December 2026")),
   ("American negotiators flew to New Delhi for three days of talks, and the deal was carried to Miami.", ("group", 0)),
   ("Twelve days after that notice, the leaders met at the G20.", FX(type="timeline", title="Ten months to Miami", items=[["Feb 2026", "Framework, 18%"], ["Feb 2026", "Court ruling"], ["Jul 2026", "Section 301, 10%"], ["3 Dec 2026", "Up to 25% proposed"], ["Miami", "17% deal"]], active=4)),
   ("Here is how the Prime Minister described the deal, in his own words.", ("g20", 18)),
 ]),
 film("Miami, United States", "In his own words", "Prime Minister Modi on the India-US trade agreement.", "g20", 16, 30,
      "In this official video, Prime Minister Modi says the deal is a powerful one for India's future and for its farmers, fishermen, workers, youth and startups.",
      S_MIAMI, tag="OFFICIAL FILM", speaker={"name": "Narendra Modi", "role": "Prime Minister of India • Miami, G20"}),
 ch("BUSINESS", "Miami, United States", "What India gets", "Act four. What India gets.",
    "$30 BN", "labour-intensive exports", ["Seventeen per cent", "1,850 categories exempt", "Phones, medicines zero"], S_GAINS, [
   ("Start with the rate: seventeen per cent on eligible goods, and the government says that is lower than India's competitors pay.", FX(type="number", value=17, suffix="%", label="the proposed rate for eligible Indian goods", sub="government: lower than peer economies", kicker="The rate")),
   ("Why does that matter so much?", FX(type="title", kicker="The real contest", text="Price against rivals")),
   ("Because an American buyer compares prices from India with those from Vietnam, Bangladesh or China, down to the last cent.", ("pg_msme", 33)),
   ("A few percentage points can decide where a big order goes.", ("pg_msme", 48)),
   ("More than eighteen hundred and fifty product categories, covering about sixteen billion dollars of exports, are exempt from the additional duty.", FX(type="number", value=1850, suffix="+", label="product categories exempt", sub="about $16 billion of Indian exports", kicker="Exemptions")),
   ("The biggest relief is for jobs-heavy sectors: textiles, leather, gems and jewellery, toys and home decor.", "pib_win"),
   ("Those exports are worth about thirty billion dollars a year.", FX(type="number", value=30, prefix="$", suffix=" BN", label="labour-intensive exports to the US", sub="textiles • leather • gems and jewellery • toys", kicker="The big relief")),
   ("Textiles alone get better access for about ten billion dollars of exports.", "pib_tex"),
   ("Indian smartphones keep zero-duty access, the Commerce Minister says.", FX(type="ring", value=0, suffix="%", label="duty on Indian smartphones", sub="zero-duty access continues", kicker="Phones")),
   ("Generic medicines, about fourteen billion dollars of exports, also stay free of the additional duty.", "pib_pharma"),
   ("For gems and jewellery, America is a market of about forty-four billion dollars.", "pib_gems"),
   ("Gold and silver jewellery, cut and polished diamonds and coloured gemstones are on the list.", FX(type="title", kicker="Gems and jewellery", text="Gold • Diamonds • Gemstones")),
   ("Auto parts get a preferential quota, and some tariffs on aircraft parts go.", FX(type="title", kicker="Industry", text="Auto and aircraft parts")),
   ("Watch the Commerce Minister explain who gains, at his briefing in Miami.", ("pg_msme", 12)),
 ]),
 film("Miami, United States", "Who gains", "Commerce Minister Piyush Goyal on the labour-intensive sectors.", "pg_msme", 0, 71,
      "In this official video, Commerce Minister Piyush Goyal says labour-intensive sectors worth about thirty billion dollars of exports get comparatively advantageous tariffs.",
      S_GAINS, tag="OFFICIAL FILM", speaker={"name": "Piyush Goyal", "role": "Commerce and Industry Minister • Miami"}),
 ch("NATIONAL", "New Delhi", "The red lines", "Act five. The red lines.",
    "NO ENTRY", "for GM food and staples", ["Dairy not on table", "Cereals, millets kept out", "Apples by quota"], S_FARM, [
   ("Every trade deal is a give and take, and in India the question is always the same: what about the farmer?", "pib_shield"),
   ("Here, the government drew hard lines.", FX(type="title", kicker="The farm shield", text="Hard lines")),
   ("Genetically modified food gets no entry into India.", FX(type="title", kicker="Kept out", text="No GM food")),
   ("Rice, wheat, millets such as bajra and jowar, maize, soybean and poultry are all kept out of the deal.", "pib_agri"),
   ("Fuel ethanol and tobacco are also on the protected list.", FX(type="title", kicker="Also protected", text="Ethanol • Tobacco")),
   ("And dairy, Mr Goyal told reporters, is not on the table at all.", FX(type="quote", text="Dairy is not on the table.", name="Piyush Goyal", role="Commerce and Industry Minister • Miami")),
   ("He says none of India's ten trade agreements has given any concession on dairy.", FX(type="number", value=10, label="trade agreements, no dairy concession", sub="Commerce Minister, Miami briefing", kicker="Dairy")),
   ("Where India did open its market, it did so in measured steps.", "pg_nocomp"),
   ("Take apples: India already has a minimum import price of fifty rupees a kilo.", FX(type="number", value=50, prefix="Rs ", suffix="/KG", label="minimum import price for apples", sub="existing safeguard", kicker="Apples")),
   ("American apples get a quota, but the minister says they will still land in India at about one hundred and five rupees a kilo.", FX(type="versus", title="Apples at the Indian port", left=["Rs 75", "BENCHMARK"], right=["Rs 105", "US QUOTA APPLES"], note="landed price per kilo, Commerce Minister")),
   ("That keeps them above the seventy-five rupee benchmark that protects apple growers in the hills.", ("pg_apple", 55)),
   ("He even says he may ask for a higher minimum price, to give apple farmers more protection.", ("pg_apple", 96)),
   ("Here is the minister on the farm red lines, in his own words.", ("pg_farm", 14)),
 ]),
 film("Miami, United States", "The farm shield", "Commerce Minister Piyush Goyal on what stays out of the deal.", "pg_farm", 0, 116,
      "In this official video, Commerce Minister Piyush Goyal says genetically modified food, cereals, millets, maize, soybean and poultry stay outside the deal.",
      S_FARM, tag="OFFICIAL FILM", speaker={"name": "Piyush Goyal", "role": "Commerce and Industry Minister • Miami"}),
 ch("NATIONAL", "India", "The people behind the numbers", "Act six. The people behind the numbers.",
    "$149 BN", "US goods trade with India", ["Spices, tea, coffee", "Shrimp and fish", "Buying American"], S_PEOPLE, [
   ("Picture a tea garden in Assam, a spice farm in Kerala, and a banana grower in Maharashtra.", ("pg_zero", 10)),
   ("Their spices, tea, coffee, bananas and citrus fruits will have zero-duty access to the American market.", FX(type="ring", value=0, suffix="%", label="US duty on Indian spices, tea and coffee", sub="plus bananas, citrus and other fruit", kicker="Farm exports")),
   ("On the coast, shrimp and fish exporters get a duty lower than their competitors, the minister says.", ("pg_marine", 7)),
   ("Andhra Pradesh Chief Minister N Chandrababu Naidu says Indian shrimp will get a competitive duty advantage.", FX(type="quote", text="Indian shrimp will get a competitive duty advantage in the US market.", name="N Chandrababu Naidu", role="Chief Minister, Andhra Pradesh")),
   ("Basmati rice is also named among the new export openings.", FX(type="title", kicker="Rice exports", text="Basmati")),
   ("America is one of India's largest export markets.", FX(type="number", value=149, prefix="$", suffix=" BN", label="US goods trade with India in 2025", sub="goods and services: nearly $250 billion • PIB", kicker="The market")),
   ("And India's exports are already rising: in November, goods exports reached forty-two billion dollars, up from under thirty-eight a year earlier.", FX(type="versus", title="India's goods exports in November", left=["$37.9 BN", "NOV 2025"], right=["$42.1 BN", "NOV 2026"], note="Ministry of Commerce data, December 2026")),
   ("What does India give?", FX(type="title", kicker="The other side", text="What India gives")),
   ("India cuts or removes duties on many American industrial goods.", "nm_close"),
   ("And it intends to buy about five hundred billion dollars of American products over five years, if supply and prices work.", FX(type="number", value=500, prefix="$", suffix=" BN", label="US goods India intends to buy", sub="over five years • energy, aircraft, GPUs", kicker="The purchase")),
   ("That means energy, aircraft and the chips that power artificial intelligence.", "pib_500"),
   ("The minister says it helps India spread its energy supplies after the crisis in West Asia.", ("pg_offers", 28)),
   ("Here he is on the farm goods that will now travel duty-free.", ("pg_zero", 0)),
 ]),
 film("Miami, United States", "Zero duty", "Commerce Minister Piyush Goyal on zero-duty farm exports.", "pg_zero", 0, 38,
      "In this official video, Commerce Minister Piyush Goyal says spices, tea, coffee and several fruits get zero-duty access in the United States.",
      S_PEOPLE, tag="OFFICIAL FILM", speaker={"name": "Piyush Goyal", "role": "Commerce and Industry Minister • Miami"}),
 ch("WORLD", "Brussels and Washington", "Not signed, sealed and delivered", "Act seven. Not signed, sealed and delivered.",
    "2030", "the $500 bn target", ["Legal text next", "Objections raised", "Ten trade deals"], S_NEXT, [
   ("So is the deal done?", FX(type="title", kicker="The real question", text="Is it done?")),
   ("Not yet: the agreement takes effect only after the final legal text is signed and both countries complete their own procedures.", "pib_back"),
   ("Reports say that could take two to three months.", FX(type="number", value=3, suffix=" MONTHS", label="up to, for the legal text", sub="reported estimate: two to three months", kicker="The wait")),
   ("Until then, the seventeen per cent is an understanding, and America's trade inquiry runs its own course.", FX(type="versus", title="Where things stand", left=["17%", "AGREED RATE"], right=["LEGAL", "TEXT PENDING"], note="Section 301 process continues in Washington")),
   ("Not everyone is convinced.", FX(type="title", kicker="The objections", text="The critics")),
   ("The Congress party says the terms are opaque and tilted towards Washington, and the trade think-tank GTRI has questioned the large purchase commitment.", FX(type="title", kicker="Opposition • GTRI", text="Opaque? Too costly?")),
   ("The government says there is no compromise whatsoever on farmers, small businesses or India's national interest.", FX(type="quote", text="No compromise on our national interests.", name="Piyush Goyal", role="Commerce and Industry Minister")),
   ("Mr Goyal says India has signed ten trade agreements in about four and a half years, opening a market worth sixty trillion dollars.", FX(type="versus", title="Markets opened by trade deals", left=["$10 TN", "BEFORE 2014"], right=["$60 TN", "10 DEALS, 4.5 YEARS"], note="Commerce Minister Piyush Goyal")),
   ("In the same few weeks, India concluded talks with Canada, and from Miami the Prime Minister flew to Brussels to sign its deal with the European Union.", "depart"),
   ("For a weaver, a fisherman or a phone maker, the test is simple: more orders, and more jobs.", "pib_win"),
   ("Last year, the tariff wall stood at fifty per cent.", FX(type="number", value=50, suffix="%", label="the tariff wall of 2025", sub="Russian oil duty plus 25% tariff", kicker="Then")),
   ("Now, with two signatures in Miami, it is set to come down to seventeen.", FX(type="number", value=17, **{"from": 50}, suffix="%", label="the proposed rate after Miami", sub="on eligible Indian goods", kicker="Now")),
   ("The next step is the final signature, and the race to five hundred billion dollars by twenty thirty.", ("sign", 36)),
 ]),
]

if __name__ == "__main__":
    d = feature(3, "india_us_trade_deal", "India-US trade deal: from fifty per cent to seventeen", "VNN Special",
                "Last year, Indian goods faced one of the steepest tariffs America charged anyone: fifty per cent. On the sidelines of the G20 in Miami, it came down to a proposed seventeen. In this VNN Special: how India got from fifty to seventeen, what your farmer, weaver and fisherman gain, and the questions that are still open.",
                CH, MEDIA, youtube={
                    'title': "India-US Trade Deal Explained: From 50% Tariff to 17%, What India Gets | VNN Special",
                    'hook': "FROM 50% TO 17%", 'hook2': 'WHO GAINS • WHAT INDIA GIVES',
                    'first': "India-US trade deal explained: how the US tariff on Indian goods fell from 50% to a proposed 17% after Piyush Goyal and Jamieson Greer signed the interim trade agreement at the G20 in Miami with PM Modi and President Trump – textiles, smartphones, generic medicines, farm red lines, dairy, and the $500 billion target.",
                    'tags': ['India US trade deal', 'India US trade deal explained', 'India US interim trade agreement', 'India US BTA', '17% tariff India', 'Trump tariff India', 'Modi Trump Miami', 'G20 Miami', 'Piyush Goyal', 'Jamieson Greer', 'Section 301 India', 'Mission 500', 'dairy not on the table', 'India US trade deal farmers'],
                    'hashtags': ['#IndiaUSTradeDeal', '#ModiTrump', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (16 Dec 2026): Narendra Modi 'India-US Bilateral Trade Agreement signed in Miami' 2.31M/1 d; Ankit Inspires India 848K/18 h; The Chanakya Dialogues 674K/18 h; Sushant Sinha 556K/22 h; Apni Pathshala 483K/1 d; Palki Sharma 329K/13 h; X: #IndiaUSTradeDeal top trend"})
    d["feature"].update(made="16 Dec 2026", facts_as_of="16 Dec 2026 (interim agreement concluded in Miami 14 Dec US time; legal text and domestic procedures pending; Section 301 notice of 3 Dec)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "3_india_us_trade_deal.json"), "w"), ensure_ascii=False, indent=1)
