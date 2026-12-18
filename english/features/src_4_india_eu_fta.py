"""VNN Special 4 – Specials v3 "impact story" in the VNN Special programme look (Vijay, 6 Dec 2026).

Theme: the India-EU Free Trade Agreement, signed in Brussels on 16 Dec 2026 by Commerce Minister Piyush Goyal and EU Trade
Commissioner Maros Sefcovic in the presence of PM Modi, European Commission President Ursula von der Leyen and European Council
President Antonio Costa ("mother of all deals"; India's largest FTA). Arc: the signatures in Brussels -> nineteen years (2007
launch, 2013 suspension, 2022 relaunch, 27 Jan 2026 conclusion in New Delhi, Council authorisation 9 Dec) -> what India's
workers get (99.5% of exports preferential, 90.7% duty-free from day one, USD 33 bn labour-intensive exports to zero; textiles
12%->0, leather 17%->0, marine up to 26% cut) -> what Europe gets (96.6% of EU goods; cars 110%->10% within 250,000 a year, wine
150%->20-30%, spirits 40%, machinery 44%->0; EUR 4 bn a year saved) -> the red lines (dairy no access; rice, sugar, cereals,
poultry protected; ~87% of farm tariff lines preferential for India) -> beyond goods (144 services subsectors, mobility,
Horizon Europe, EUR 500 mn climate platform, all 27 EU leaders meet the PM) -> not in force yet (European Parliament consent,
tariff cuts expected by mid-2027; objections: Congress on CBAM/steel and the trade deficit, GTRI on CBAM; government: CBAM
most-favoured-nation assurance, "win-win"). Facts as of 18 Dec 2026.

Slot 4 replaces Special 4 'Census 2027' (made 2 Dec 2026, off air since ~10 Dec; the lowest slot whose Special is off air).

Trend signal (18 Dec 2026, YouTube search, this week, sorted by views &sp=CAMSAggD): Brussels / India-EU FTA ≈ 9M in two days –
ANI 'Meloni … shakes hands only with PM Modi in Brussels' 3.15M/1 d (outlet, not used); NDTV Profit 'Goyal accidentally drops
MoU at India-EU FTA signing' 1.74M/1 d; ANI Meloni selfie 1.10M/1 d; Firstpost 1.42M/1 d; IBC World 720K/1 d; StudyIQ
'India's Biggest Weapon in Trade Deals – Piyush Goyal' 743K/15 h; Narendra Modi 'Smiles, hugs and warm camaraderie … EU leaders
in Belgium' 506K/19 h + 'musical welcome' 325K/1 d; Indian Express Hindi 'India-EU Trade Deal …' 424K/1 d; The Chanakya Dialogues
'Mother of All Deals' 346K/18 h. X trending India 18 Dec 07:00: #IndiaEUTradeDeal 18.9K, Brussels 36.8K, 'Mother of All Deals';
Narendra Modi (X) 'Amazing conversations with European leaders' 770.7K views; Piyush Goyal (X) 'hat-trick' 343.8K views.

Voices (owners' own uploads on X, watched on contact sheets, speech transcribed with faster-whisper):
 - Piyush Goyal (X) 16 Dec 2026: the signing ceremony film (111 s) – EU master of ceremonies announces the signatories, signing.
 - Piyush Goyal (X) 16 Dec 2026: PM Modi at the joint press meet in Brussels (48 s, Hindi): "history will remember … barriers …
   India and the European Union were building new bridges".
 - Piyush Goyal (X) 16 Dec 2026: Goyal at his Brussels press conference on sector gains (94 s, English: textiles up to 12% to
   zero, leather and footwear 17% to zero, marine products preferential from 26% downwards, gems from 4%, …).
 - Piyush Goyal (X) 16 Dec 2026: Goyal on agriculture and dairy (42 s, English: "Dairy has been kept out of the agreement").
 - PIB India (X) 17 Dec 2026: EU leaders' meeting film (75 s, music) – no speaker.
 - European Commission President Ursula von der Leyen and Commissioner Maros Sefcovic: no owner-uploaded speaking clip found in a
   downloadable form (their press-meet clips on X are agency uploads – banned) -> their words from the Commission's own press
   release IP/26/2838 as quote cards.
No agency/outlet clip used (ANI, DD News, PTI, NDTV clips of the same events are banned, rule 'NEVER another outlet's video').
No stock shots: official photos/videos and VNN graphics only."""
import json, os
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/amplify_video/{}"
PGV = "Piyush Goyal (X) • File video"
PGI = "Piyush Goyal (X) • Infographic"
NMP = "Narendra Modi (X) • File photo"
PIBV = "PIB India (X) • File video"
MEA = "MEA India (X) • File photo"
MEDIA = {
    # --- films / official video ---
    # Piyush Goyal (X) 16 Dec 2026 'IT'S A HAT-TRICK' (111 s, 1920x1080): 0-17 Costa, Modi, von der Leyen stand at the desks while the
    # EU master of ceremonies announces the signatories; 18-30 Goyal and Sefcovic arrive and sit; 36-72 signing; 72-90 documents held
    # up, applause; 95-110 handshakes, the five join hands.
    "sign": {"image": V.format("2133220254356811777/vid/avc1/1920x1080/0qcq0_hbeSEnUtG5.mp4"), "credit": PGV},
    # Piyush Goyal (X) 16 Dec 2026 (48 s): PM Modi at the joint press meet, Indian and EU flags; Hindi: 'in 2026 the world faced many
    # challenges … conflicts, economic uncertainty, supply-chain disruption … history will remember that when new barriers were being
    # put up everywhere, India and the European Union were building new bridges together'.
    "pm": {"image": V.format("2133229767466065920/vid/avc1/1920x1080/Q6RQ7afh5ZWbISqD.mp4"), "credit": PGV},
    # Piyush Goyal (X) 16 Dec 2026 (94 s): Goyal at a press table with the Indian flag; sector gains read out (see docstring).
    "pg_sec": {"image": V.format("2133320086949933056/vid/avc1/1920x1080/pJauq31LRrlH-27z.mp4"), "credit": PGV},
    # Piyush Goyal (X) 16 Dec 2026 (42 s): 'Several agricultural products have been kept out … Dairy has been kept out …'
    "pg_dairy": {"image": V.format("2133318732923731968/vid/avc1/1920x1080/g99Zr9n_a1R24XZO.mp4"), "credit": PGV},
    # PIB India (X) 17 Dec 2026 (75 s, music): 0-4 the PM with all EU leaders at the family photo (Meloni selfie), 12 walk on the red
    # carpet, 24 selfie with the Czech PM, 28-32 Macron and Merz, 36-76 the PM greeting EU leaders one by one.
    "selfie": {"image": V.format("2133464572803821568/vid/avc1/1920x1080/j9A-sSCMRDa9c-_B.mp4"), "credit": PIBV},
    # PIB India (X) 16 Dec 2026 (28 s): 0-3 Costa, Modi, von der Leyen join hands; 4-7 Goyal and Sefcovic hold up the signed FTA;
    # 8-27 other documents signed (Jaishankar; security and defence; research).
    "pib_sign": {"image": V.format("2133235698899763203/vid/avc1/1920x1080/6WXKtBAYo8wGB48P.mp4"), "credit": PIBV},
    # PIB India (X) 16 Dec 2026 (20 s): the PM lands in Brussels – guard of honour 0-2, steps down 2-5, welcomed 6-19.
    "arrive": {"image": V.format("2133125237399314432/vid/avc1/1920x1080/-ZEOeAsuxhhl3osG.mp4"), "credit": PIBV},
    # --- photos ---
    "nm_sign": {"image": X.format("HZrKFZ9aQAAABpv"), "credit": NMP},                 # Goyal, Costa, Modi, von der Leyen, Sefcovic, signed copies
    "vdl_hands": {"image": X.format("HZrWb9WXcAAEXco"), "credit": "Ursula von der Leyen (X) • File photo"},   # Costa, Modi, von der Leyen join hands
    "jan_up": {"image": X.format("G_qGj6MXMAAWIwB"), "credit": NMP},                  # New Delhi, 27 Jan 2026: raised hands
    "jan_hands": {"image": X.format("G_qGlNdbMAAzpp6"), "credit": NMP},               # New Delhi, 27 Jan 2026: joined hands
    "eu_walk": {"image": X.format("HZtiTVaakAAdUX5"), "credit": NMP},                 # red carpet, EU leaders' meeting
    "eu_macron": {"image": X.format("HZtiTVbbEAA-S15"), "credit": NMP},               # the PM with President Macron and President Costa
    "eu_vdl": {"image": X.format("HZtiTVdbUAAsBp1"), "credit": NMP},                  # the PM with von der Leyen and Cyprus President
    "eu_group": {"image": X.format("HZtiTVibkAAQcSK"), "credit": NMP},                # the PM among EU leaders, laughing
    "eu_family": {"image": X.format("HZtiTVhbcAAgAUJ"), "credit": NMP},               # family photo, Conseil europeen
    "eu_selfie": {"image": X.format("HZtiTVhbMAEuZ6D"), "credit": NMP},               # selfie with the Czech PM
    "eu_shake": {"image": X.format("HZtiTVebQAA2XaU"), "credit": NMP},                # handshake with Slovak PM
    "mea_bye": {"image": X.format("HZv9dJqXIAAp_Os"), "credit": MEA},                 # the PM waves from the aircraft door, leaving Belgium
    # Piyush Goyal (X) 16 Dec 2026 infographics on the FTA (portrait; shown fitted, never cropped)
    "ig_25": {"image": X.format("HZrAMdxbkAAHnK4"), "credit": PGI, "textimg": True},
    "ig_33": {"image": X.format("HZrARCUawAAMZNJ"), "credit": PGI, "textimg": True},
    "ig_995": {"image": X.format("HZrASUMbkAAmZMU"), "credit": PGI, "textimg": True},
    "ig_farm": {"image": X.format("HZrATnzbgAAl8lP"), "credit": PGI, "textimg": True},
    "ig_144": {"image": X.format("HZrAU5MbwAAsD33"), "credit": PGI, "textimg": True},
    "ig_marine": {"image": X.format("HZrAbK-asAAOlyB"), "credit": PGI, "textimg": True},
    "ig_eng": {"image": X.format("HZrAlqvakAAkRlT"), "credit": PGI, "textimg": True},
    "ig_gems": {"image": X.format("HZrAmiyboAEERpX"), "credit": PGI, "textimg": True},
    "ig_leather": {"image": X.format("HZrAniLaoAAlkoB"), "credit": PGI, "textimg": True},
    "ig_med": {"image": X.format("HZrAoUSbYAEB6eq"), "credit": PGI, "textimg": True},
    "ig_tex": {"image": X.format("HZrApP4a8AEmlEd"), "credit": PGI, "textimg": True},
    "doc_hat": {"image": X.format("HZy4V7pbQAAexnB"), "credit": "Dept of Commerce, GoI (X) • Infographic", "textimg": True},
}

def FX(**k): return {"fx": k}

S_SIGN = ("European Commission press release IP/26/2838, 16 Dec 2026 'EU and India sign landmark Free Trade Agreement' (signed by Maros "
          "Sefcovic and Piyush Goyal in the presence of von der Leyen, Modi and Costa; von der Leyen and Sefcovic quotes; 'mother of all "
          "deals … mother of all dividends') ; Narendra Modi (X) 16 Dec 2026 ('LARGEST EVER FTA in our history … 99.5% … 2 billion people "
          "and 25% of the world's GDP') ; Piyush Goyal (X) 16 Dec 2026 ('IT'S A HAT-TRICK … 3 trade deals in just four days … $25 trillion "
          "partnership') ; PIB India (X) 16 Dec 2026 signing video ; Associated Press / Washington Times 16 Dec 2026 ; "
          "https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2838 ; https://x.com/narendramodi/status/2133239603377393993 ; "
          "https://x.com/PiyushGoyal/status/2133220832952627358 ; https://x.com/PIB_India/status/2133238212655230992 ; "
          "https://www.washingtontimes.com/news/2026/dec/16/india-eu-sign-mother-deals-build-trade-partnerships-away-united/")
S_HIST = ("European Commission IP/26/2838 (talks started 2007, suspended 2013, relaunched 2022, concluded January 2026) ; PIB 27 Jan 2026 "
          "release 2219065 (concluded at the 16th India-EU Summit; India's 22nd FTA partner; goods trade 2024-25 USD 136.54 bn) ; Jairam "
          "Ramesh (X) 17 Dec 2026 (16 rounds from June 2007, suspended May 2013) ; Euronews / Brussels Times 9-10 Dec 2026 (Council "
          "authorised signature and provisional application on 9 Dec) ; Yahoo Finance / IntelliNews 17 Dec 2026 (both sides cutting "
          "dependence on the US market) ; https://pib.gov.in/PressReleasePage.aspx?PRID=2219065 ; "
          "https://x.com/Jairam_Ramesh/status/2133400216946831569 ; https://www.brusselstimes.com/2444678/eu-council-greenlights-singing-of-e180-billion-trade-pact-with-india ; "
          "https://finance.yahoo.com/economy/policy/articles/india-eu-sign-free-trade-045126083.html ; "
          "https://fortune.com/2026/01/27/india-eu-reach-mother-of-all-trade-agreements-after-nearly-20-years-of-talks ; "
          "India-UAE CEPA (Feb 2022), India-Australia ECTA (Apr 2022), India-EFTA TEPA (Mar 2024), India-UK CETA (Jul 2025): Commerce Ministry ; "
          "https://www.tribuneindia.com/news/india/india-uk-seal-landmark-fta/amp")
S_GAINS = ("Piyush Goyal (X) 16 Dec 2026 (96.8% of EU tariff lines, 99.5% of India's exports by value, 90.7% duty-free from day one; USD 33 bn "
           "labour-intensive exports at zero duty; Tirupur, Agra, Kolhapuri chappals, Jaipur and Surat) ; Dept of Commerce (X) 18 Dec 2026 "
           "(same figures) ; Piyush Goyal (X) 16 Dec 2026 video (textiles up to 12% to zero, leather and footwear 17% to zero, marine "
           "products preferential from 26% downwards, gems from 4%) ; Piyush Goyal (X) infographics (EU textile and clothing import "
           "market USD 288.9 bn; leather USD 110 bn; engineering up to 22%, EU market ~USD 2.2 tn; ~3 crore fishers) ; Press Network of "
           "India 17 Dec 2026 (same sector table) ; YourStory 17 Dec 2026 ; Yahoo Finance / IntelliNews 17 Dec 2026 (12% gap against "
           "least-developed countries such as Bangladesh) ; https://x.com/PiyushGoyal/status/2133229208210194554 ; "
           "https://x.com/PiyushGoyal/status/2133324752563638495 ; https://x.com/DoC_GoI/status/2133783085598785815 ; "
           "https://www.pninews.com/india-eu-fta-a-historic-opening-of-europes-markets-for-indian-goods-services-and-jobs/ ; "
           "https://yourstory.com/2026/12/india-and-eu-seal-historic-fta-after-nearly-two-decades")
S_EUGETS = ("Council of the EU 9 Dec 2026 (cars up to 110% to 10% within an annual quota of 250,000; machinery up to 44% to zero; "
            "pharmaceuticals 11% to zero; chemicals up to 22% to zero; wine 150% to 20-30%; spirits up to 150% to 40%; beer 110% to 50%; "
            "olive oil zero) as reported by Brussels Times, Euronews and Maritime Gateway ; European Commission IP/26/2838 (tariffs cut on "
            "96.6% of EU goods exports; about EUR 4 bn a year saved; EU exports to India up 54% by 2037; EUR 180 bn of goods and services "
            "trade, 800,000 EU jobs) ; PIB 27 Jan 2026 (quota-based liberalisation for EU cars with reciprocal access for Indian-made "
            "cars) ; https://euronews.com/2026/12/10/eu-india-trade-deal-member-states-give-green-light-to-signature ; "
            "https://www.brusselstimes.com/2444678/eu-council-greenlights-singing-of-e180-billion-trade-pact-with-india ; "
            "https://www.maritimegateway.com/eu-council-india-eu-fta-signing/ ; https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2838")
S_FARM = ("PIB 27 Jan 2026 release 2219065 (dairy: no market access; cereals, poultry, soymeal, certain fruits and vegetables protected; "
          "tea, coffee, spices, fruit and vegetables, processed foods gain) ; European Commission IP/26/2838 (EU protects sugar, rice, beef, "
          "chicken meat and honey) ; Piyush Goyal (X) 16 Dec 2026 video ('Dairy has been kept out of the agreement') and infographic "
          "(about 87% of farm tariff lines get preferential EU access – tea, coffee, spices, grapes) ; Yahoo Finance / IntelliNews 17 Dec "
          "2026 (dairy, rice, sugar, beef, honey, chicken and cereals excluded) ; https://x.com/PiyushGoyal/status/2133324735090163837 ; "
          "https://pib.gov.in/PressReleasePage.aspx?PRID=2219065 ; https://finance.yahoo.com/economy/policy/articles/india-eu-sign-free-trade-045126083.html ; "
          "https://euronews.com/2026/12/10/eu-india-trade-deal-member-states-give-green-light-to-signature")
S_BEYOND = ("PIB 27 Jan 2026 release 2219065 (144 EU services subsectors, EU access to 102 Indian subsectors; 37 sectors for contractual "
            "service suppliers, 17 for independent professionals; social security agreement talks within five years; students and "
            "post-study work; traditional medicine practitioners) ; Press Network of India 17 Dec 2026 (stays up to 3 years for managers "
            "and specialists; Horizon Europe EUR 93.5 bn; climate MoU EUR 500 mn) ; ANI / Ursula von der Leyen 16 Dec 2026 (partnership "
            "platform for climate support, EUR 500 mn) ; Dr S Jaishankar (X) 16 Dec 2026 (Horizon Europe association, Trade and "
            "Technology Council upgrade) ; Ministry of Information and Broadcasting (X) 16 Dec 2026 (first time the leaders of India and the "
            "EU's member states meet together) ; PIB India (X) 17 Dec 2026 selfie film ; Narendra Modi (X) 17 Dec 2026 ('Amazing "
            "conversations with European leaders') ; https://x.com/vonderleyen/status/2133253316993785983 ; "
            "https://x.com/PIB_India/status/2133465188485468580 ; https://x.com/narendramodi/status/2133411880479981674 ; "
            "https://www.pninews.com/india-eu-fta-a-historic-opening-of-europes-markets-for-indian-goods-services-and-jobs/")
S_NEXT = ("European Commission IP/26/2838 (the agreement now requires the European Parliament's consent) ; Yahoo Finance / IntelliNews 17 Dec "
          "2026 (Commerce Secretary Rajesh Agrawal: ratification 3-4 months plus about a month; tariff cuts expected by mid-2027; no CBAM "
          "exemption, most-favoured-nation assurance, high-level CBAM dialogue, EUR 500 mn package) ; Clash Report 17 Dec 2026 (European "
          "Parliament trade committee chair expects a vote in April or May 2027, entry into force around 1 June) ; National Herald / PTI "
          "and ThePrint (Congress: no CBAM exemption for steel and aluminium; tariff concessions on 96% of EU exports; trade deficit) ; "
          "Jairam Ramesh (X) 17 Dec 2026 ('concerns … remain as relevant today') ; Outlook Business (GTRI on CBAM costs) ; News On AIR 29 Jan "
          "2026 (Goyal: a win-win deal) ; ANI / Modi 16 Dec 2026 (doubling trade over the next five years) ; "
          "https://finance.yahoo.com/economy/policy/articles/india-eu-sign-free-trade-045126083.html ; "
          "https://clashreport.com/world/articles/india-eu-free-trade-agreement-signed-brussels-gsbkgnnwmcq ; "
          "https://www.nationalheraldindia.com/national/cong-flags-concerns-over-eu-fta-warns-of-risks-to-steel-aluminium-domestic-industry ; "
          "https://x.com/Jairam_Ramesh/status/2133400216946831569 ; "
          "https://www.outlookbusiness.com/amp/story/economy-and-policy/how-eus-cbam-expansion-is-adding-new-challenges-for-india-despite-the-fta ; "
          "https://www.newsonair.gov.in/union-minister-piyush-goyal-rejects-congress-criticism-of-india-eu-free-trade-agreement")

CH = [
 ch("WORLD", "Brussels, Belgium", "Two pens in Brussels", "Act one. Two pens in Brussels.",
    "2 BN", "people in one trade zone", ["Signed in Brussels", "Goyal and Sefcovic", "Modi, von der Leyen, Costa"], S_SIGN, [
   ("Picture a long blue desk in Brussels, two flags behind it, India's tricolour and the circle of European stars.", ("sign", 2)),
   ("Behind the desk stand Prime Minister Narendra Modi, European Council President Antonio Costa and European Commission President Ursula von der Leyen.", ("sign", 8)),
   ("At the desk sit two people with pens: Commerce Minister Piyush Goyal and the European Union's trade chief, Maros Sefcovic.", ("sign", 40)),
   ("They sign the India-European Union Free Trade Agreement, nearly two decades after the talks began.", FX(type="title", kicker="Brussels • EU-India Leaders' Meeting", text="Deal signed")),
   ("The Prime Minister called it the largest free trade agreement in India's history.", FX(type="quote", text="The LARGEST EVER FTA in our history.", name="Narendra Modi", role="Prime Minister • Brussels", photo=X.format("HZrKFZ9aQAAABpv"))),
   ("Both sides call it the mother of all deals.", "nm_sign"),
   ("It links nearly two billion people.", FX(type="number", value=2, suffix=" BILLION", label="people in the India-EU trade zone", sub="India + 27 EU countries", kicker="The scale")),
   ("Together, India and the European Union make up about a quarter of the world's economy.", FX(type="ring", value=25, suffix="%", label="share of world GDP", sub="India + European Union", kicker="The economy")),
   ("India's Commerce Minister calls it a twenty-five trillion dollar partnership.", "ig_25"),
   ("And it came at the end of a remarkable run: three trade deals for India in just four days.", FX(type="timeline", title="Three deals in four days", items=[["Ottawa", "Canada: talks concluded"], ["Miami", "US: interim deal"], ["Brussels", "EU: FTA signed"]], active=2)),
   ("The three leaders joined hands for the cameras.", "vdl_hands"),
   ("For a weaver in Tiruppur or a shoemaker in Agra, this signature decides what their work will cost in Europe.", "ig_33"),
   ("So why did it take so long, and who gains what?", ("pib_sign", 4)),
   ("First, the moment itself, as it was filmed in Brussels.", ("sign", 72)),
 ]),
 film("Brussels, Belgium", "The signing", "The signing of the India-EU Free Trade Agreement in Brussels.", "sign", 0, 75,
      "This official video shows Commerce Minister Piyush Goyal and EU Trade Commissioner Maros Sefcovic signing the India-EU Free Trade Agreement in Brussels.",
      S_SIGN, tag="OFFICIAL FILM"),
 ch("WORLD", "New Delhi and Brussels", "Nineteen years", "Act two. Nineteen years.",
    "2007", "the year talks began", ["Launched 2007", "Frozen 2013", "Done in 2026"], S_HIST, [
   ("The story begins in twenty oh-seven, when India and the European Union first sat down to talk about free trade.", FX(type="title", kicker="2007", text="The first talks")),
   ("Over six years, they held sixteen rounds of talks.", FX(type="number", value=16, suffix=" ROUNDS", label="of negotiations", sub="2007 to 2013", kicker="The long haul")),
   ("Then, in twenty thirteen, the talks stopped, with the two sides far apart on cars, wine, dairy and visas for professionals.", FX(type="title", kicker="2013", text="Talks frozen")),
   ("For nine years, nothing moved.", FX(type="number", value=9, suffix=" YEARS", label="of silence", sub="2013 to 2022", kicker="The freeze")),
   ("In the meantime, India sealed trade deals with others, from the UAE and Australia to, later, Britain.", FX(type="timeline", title="India's other trade deals", items=[["2022", "UAE, Australia"], ["2024", "EFTA"], ["2025", "Britain"], ["2026", "EU"]], active=3)),
   ("In twenty twenty-two, the talks were relaunched.", FX(type="title", kicker="2022", text="Talks relaunched")),
   ("This January, at a summit in New Delhi, the leaders announced the deal was done.", "jan_up"),
   ("European leaders were chief guests at India's Republic Day parade that week.", "jan_hands"),
   ("In Brussels, the twenty-seven member countries then gave their approval to sign.", FX(type="timeline", title="Nineteen years to a signature", items=[["2007", "Talks begin"], ["2013", "Talks frozen"], ["2022", "Relaunched"], ["Jan 2026", "Concluded"], ["Dec 2026", "Signed"]], active=4)),
   ("Why now, after so long?", FX(type="title", kicker="The question", text="Why now?")),
   ("Part of the answer is a world of new tariff walls, as both India and Europe looked for partners beyond the American market.", "eu_walk"),
   ("Already, the two sides trade goods worth about one hundred and thirty-six billion dollars a year.", FX(type="number", value=136, prefix="$", suffix=" BN", label="India-EU goods trade, 2024-25", sub="exports $75.9 bn • imports $60.7 bn • PIB", kicker="The trade")),
   ("The European Union is one of India's biggest export markets.", "ig_995"),
   ("And the Prime Minister described the moment in Brussels with one image.", ("pm", 30)),
 ]),
 film("Brussels, Belgium", "Bridges, not barriers", "Prime Minister Modi on the India-EU agreement, in his own words.", "pm", 0, 48,
      "In this official video, the Prime Minister says history will remember that when new barriers were going up around the world, India and the European Union were building new bridges.",
      S_SIGN, tag="OFFICIAL FILM", speaker={"name": "Narendra Modi", "role": "Prime Minister of India • Brussels"}),
 ch("BUSINESS", "Tiruppur, Agra and Surat", "Zero at the border", "Act three. Zero at the border.",
    "$33 BN", "exports at zero duty", ["99.5% of exports", "90.7% duty-free day one", "Textiles, leather zero"], S_GAINS, [
   ("Picture a shirt stitched in Tiruppur, waiting at a European port.", "ig_tex"),
   ("Today, that shirt can pay a duty of up to twelve per cent.", FX(type="number", value=12, suffix="%", label="EU duty on Indian textiles and clothing", sub="up to, before the agreement", kicker="Today")),
   ("A shirt from Bangladesh pays nothing, because the poorest countries already enter Europe duty-free.", FX(type="versus", title="A shirt at Europe's border today", left=["12%", "MADE IN INDIA"], right=["0%", "MADE IN BANGLADESH"], note="least-developed countries already enter the EU duty-free")),
   ("Under this deal, India's textiles and clothing go to zero duty.", FX(type="versus", title="EU duty on Indian textiles and clothing", left=["12%", "BEFORE"], right=["0%", "UNDER THE FTA"], note="up to 12% today • Commerce Minister Piyush Goyal")),
   ("Leather and footwear, which pay up to seventeen per cent, go to zero too.", "ig_leather"),
   ("That is the shoe from Agra and the Kolhapuri chappal.", FX(type="title", kicker="Leather and footwear", text="Agra • Kolhapur")),
   ("Labour-heavy exports worth about thirty-three billion dollars will enter Europe at zero duty.", FX(type="number", value=33, prefix="$", suffix=" BN", label="labour-intensive exports at zero duty", sub="textiles • leather • footwear • jewellery • handicrafts", kicker="The big win")),
   ("Overall, ninety-nine point five per cent of India's exports to Europe get preferential access.", FX(type="number", value=99.5, dec=1, suffix="%", label="of India's exports by value get preferential access", sub="96.8% of EU tariff lines", kicker="Coverage")),
   ("And ninety point seven per cent go duty-free from the very first day.", FX(type="number", value=90.7, dec=1, suffix="%", label="of India's exports duty-free from day one", sub="Dept of Commerce • December 2026", kicker="Day one")),
   ("Marine products, which face duties of up to twenty-six per cent, get preferential cuts.", "ig_marine"),
   ("That matters for about three crore fishers and fish farmers along India's coasts.", FX(type="number", value=3, suffix=" CRORE", label="fishers and fish farmers", sub="Commerce Ministry estimate", kicker="The coast")),
   ("Gems and jewellery from Jaipur and Surat, engineering goods and medical devices also get easier access.", "ig_gems"),
   ("Europe's market for clothing alone is worth almost two hundred and ninety billion dollars a year.", FX(type="number", value=289, prefix="$", suffix=" BN", label="EU textile and clothing import market", sub="Commerce Ministry", kicker="The prize")),
   ("Here is the Commerce Minister, going through the list sector by sector.", ("pg_sec", 3)),
 ]),
 film("Brussels, Belgium", "Sector by sector", "Commerce Minister Piyush Goyal on what Indian exporters gain.", "pg_sec", 0, 94,
      "In this official video, Commerce Minister Piyush Goyal says duties on Indian textiles, leather and footwear come down to zero, with preferential tariffs for marine products and gems.",
      S_GAINS, tag="OFFICIAL FILM", speaker={"name": "Piyush Goyal", "role": "Commerce and Industry Minister • Brussels"}),
 ch("BUSINESS", "Brussels, Belgium", "What Europe gets", "Act four. What Europe gets.",
    "110% → 10%", "duty on EU cars", ["Cars by quota", "Wine and spirits", "Machinery to zero"], S_EUGETS, [
   ("Every trade deal is a give and take, so what does Europe get?", FX(type="title", kicker="The other side", text="What Europe gets")),
   ("India will cut or remove duties on ninety-six point six per cent of European goods.", FX(type="number", value=96.6, dec=1, suffix="%", label="of EU goods exports to India", sub="duties cut or removed • European Commission", kicker="India's offer")),
   ("The biggest change is for cars.", FX(type="title", kicker="The headline for Europe", text="Cars")),
   ("And the cuts come in steps, over several years, not overnight.", FX(type="title", kicker="Phased", text="Step by step")),
   ("India's import duty on European cars, as high as one hundred and ten per cent, falls to ten per cent.", FX(type="versus", title="Duty on a European car", left=["110%", "TODAY"], right=["10%", "WITHIN THE QUOTA"], note="Council of the EU • phased")),
   ("But only for a quota of two hundred and fifty thousand vehicles a year, and Indian-made cars get access in return.", FX(type="number", value=250000, label="EU cars a year at the lower duty", sub="annual quota • reciprocal access for Indian-made cars", kicker="The quota")),
   ("Wine, which pays one hundred and fifty per cent, comes down to between twenty and thirty.", FX(type="versus", title="India's duty on European wine", left=["150%", "TODAY"], right=["30%", "OR AS LOW AS 20%"], note="spirits 150% → 40% • beer 110% → 50% • Council of the EU")),
   ("Spirits fall to forty per cent, and beer to fifty.", FX(type="title", kicker="Drinks", text="Spirits 40% • Beer 50%")),
   ("Duties of up to forty-four per cent on machinery and electrical equipment go to zero, and so do duties on medicines and chemicals.", FX(type="versus", title="India's duty on EU machinery", left=["44%", "UP TO, TODAY"], right=["0%", "UNDER THE FTA"], note="also to zero: chemicals (up to 22%), medicines (11%) • Council of the EU")),
   ("Olive oil and processed food become duty-free.", FX(type="title", kicker="Food", text="Olive oil • Processed food")),
   ("The European Commission says its companies will save about four billion euros in duties every year.", FX(type="number", value=4, prefix="€", suffix=" BN", label="duties saved by EU firms every year", sub="European Commission", kicker="Europe's gain")),
   ("It expects European exports to India to grow by fifty-four per cent by twenty thirty-seven.", FX(type="number", value=54, suffix="%", label="rise in EU exports to India by 2037", sub="European Commission estimate", kicker="The forecast")),
   ("For you, that could mean European cars, wines and machines at lower prices, once the cuts begin.", "eu_macron"),
   ("But some doors stayed firmly shut.", FX(type="title", kicker="The red lines", text="What stays out")),
 ]),
 ch("NATIONAL", "India", "The red lines", "Act five. The red lines.",
    "0", "access for EU dairy", ["Dairy kept out", "Rice, sugar protected", "Farm exports gain"], S_FARM, [
   ("In any trade deal, the first question in India is always the same: what about the farmer?", "ig_farm"),
   ("Here, the answer begins with milk.", FX(type="title", kicker="The first red line", text="Dairy")),
   ("European dairy gets no access to the Indian market under this agreement.", FX(type="number", value=0, label="market access for EU dairy", sub="dairy kept out of the agreement • PIB", kicker="Dairy")),
   ("Cereals, poultry, soymeal and some fruits and vegetables are also protected.", FX(type="title", kicker="Also protected in India", text="Cereals • Poultry • Soymeal")),
   ("For India, these are the crops and animals that millions of small farmers depend on.", "ig_farm"),
   ("The government says none of India's trade agreements has opened its dairy market.", FX(type="quote", text="India has safeguarded its agriculture & dairy sectors.", name="Piyush Goyal", role="Commerce and Industry Minister • Brussels")),
   ("Europe kept its own red lines too: sugar, rice, beef, chicken and honey.", FX(type="versus", title="Each side's red lines", left=["DAIRY", "INDIA PROTECTS"], right=["BEEF", "EU PROTECTS"], note="India also: cereals, poultry • EU also: sugar, rice, chicken, honey • PIB, European Commission")),
   ("Now the other way round: what can Indian farmers sell?", FX(type="title", kicker="Farm exports", text="What India sells")),
   ("About eighty-seven per cent of farm tariff lines get preferential access to Europe.", FX(type="ring", value=87, suffix="%", label="of farm tariff lines get preferential EU access", sub="Commerce Ministry", kicker="Farm access")),
   ("That means tea, coffee, spices, grapes and processed foods from India become more competitive in European shops.", "ig_farm"),
   ("For a spice grower in Kerala or a grape farmer in Nashik, Europe is one of the richest markets in the world.", FX(type="title", kicker="Kerala • Nashik", text="Tea • Spices • Grapes")),
   ("But Europe's strict food-safety rules still apply to every Indian shipment; the agreement does not change them.", FX(type="title", kicker="Still in force", text="EU food-safety rules")),
   ("The minister says the deal respects the sensitivities of both India and the European Union's member countries.", ("pg_dairy", 16)),
   ("Here is the Commerce Minister on why some products were kept out by both sides.", ("pg_dairy", 6)),
 ]),
 film("Brussels, Belgium", "Kept out", "Commerce Minister Piyush Goyal on agriculture and dairy.", "pg_dairy", 0, 42,
      "In this official video, Commerce Minister Piyush Goyal says several agricultural products and dairy have been kept out of the agreement, to respect the sentiments of both sides.",
      S_FARM, tag="OFFICIAL FILM", speaker={"name": "Piyush Goyal", "role": "Commerce and Industry Minister • Brussels"}),
 ch("WORLD", "Brussels, Belgium", "Beyond goods", "Act six. Beyond goods.",
    "144", "EU services subsectors", ["Services and IT", "Jobs and mobility", "Research and climate"], S_BEYOND, [
   ("This deal is not only about shirts and cars.", FX(type="title", kicker="Beyond goods", text="People • Ideas • Services")),
   ("Indian companies get predictable access to one hundred and forty-four services sectors in Europe, from IT to education.", "ig_144"),
   ("Europe opens one hundred and two Indian services sectors in return.", FX(type="versus", title="Services opened", left=["144", "EU SECTORS FOR INDIA"], right=["102", "INDIAN SECTORS FOR EU"], note="PIB, Ministry of Commerce")),
   ("Indian professionals can work in Europe on contracts in thirty-seven sectors, and as independent professionals in seventeen.", FX(type="versus", title="Sectors the EU opens to Indian professionals", left=["37", "CONTRACT SUPPLIERS"], right=["17", "INDEPENDENT PROS"], note="PIB, Ministry of Commerce")),
   ("Managers and specialists moved by their companies can stay for up to three years, and that can be extended.", FX(type="number", value=3, suffix=" YEARS", label="stay for company transferees", sub="extendable • family members can join", kicker="Mobility")),
   ("India and Europe will also work on a social security agreement, so that Indian workers do not pay twice.", FX(type="title", kicker="Next five years", text="Social security deal")),
   ("Students get support too, with commitments on study and post-study work in Europe.", FX(type="title", kicker="Students", text="Study • Work after study")),
   ("Indian researchers and start-ups are being linked to Horizon Europe, the European Union's giant research programme.", FX(type="number", value=93.5, dec=1, prefix="€", suffix=" BN", label="Horizon Europe research programme", sub="India to be associated", kicker="Research")),
   ("And Europe is putting five hundred million euros into a new platform for clean energy in India.", FX(type="number", value=500, prefix="€", suffix=" MN", label="EU climate support package", sub="grids • storage • clean tech", kicker="Climate")),
   ("Then came a first.", FX(type="title", kicker="A first", text="27 leaders, one table")),
   ("For the first time, Prime Minister Modi met the leaders of all twenty-seven European Union countries together.", "eu_family"),
   ("There were handshakes, laughter, and the selfie that went viral across India.", "eu_selfie"),
   ("Prime Minister Modi called them amazing conversations.", "eu_group"),
   ("Watch the moment, as the government filmed it.", ("selfie", 0)),
 ]),
 film("Brussels, Belgium", "Twenty-seven leaders", "Prime Minister Modi with the leaders of the European Union in Brussels.", "selfie", 0, 55,
      "This official video shows Prime Minister Modi with the leaders of the European Union's member countries in Brussels.",
      S_BEYOND, tag="OFFICIAL FILM"),
 ch("WORLD", "Brussels and New Delhi", "Signed, not yet in force", "Act seven. Signed, not yet in force.",
    "MID-2027", "tariff cuts expected", ["European Parliament vote", "Objections raised", "Trade to double"], S_NEXT, [
   ("So, will that Agra shoe enter Europe duty-free tomorrow?", FX(type="title", kicker="The real question", text="When?")),
   ("Not yet: the European Parliament must first give its consent.", FX(type="title", kicker="Next step", text="European Parliament")),
   ("India's Commerce Secretary expects ratification to take three to four months, and the tariff cuts are expected by the middle of next year.", FX(type="timeline", title="From signature to savings", items=[["Dec 2026", "Signed"], ["Apr-May 2027", "Parliament vote expected"], ["Mid-2027", "Tariff cuts begin"]], active=0)),
   ("Not everyone is cheering.", FX(type="title", kicker="The objections", text="The critics")),
   ("The Congress party says India failed to win an exemption from Europe's carbon border tax for its steel and aluminium makers, and warns cheaper imports could widen the trade gap.", FX(type="title", kicker="Opposition • Congress", text="Carbon tax? Trade gap?")),
   ("The trade think-tank GTRI has also warned that the carbon tax could hit small exporters.", FX(type="title", kicker="Think-tank • GTRI", text="CBAM costs")),
   ("The government says India won a promise that any carbon tax relief Europe gives another country will also apply to India.", FX(type="title", kicker="The government's answer", text="Same relief as anyone")),
   ("It also points to the five hundred million euro climate package and a new high-level dialogue on the carbon tax.", "doc_hat"),
   ("Commerce Minister Goyal calls it a win-win deal for both sides.", FX(type="quote", text="This is a $25 trillion partnership connecting nearly 2 billion people.", name="Piyush Goyal", role="Commerce and Industry Minister • Brussels")),
   ("Europe's trade chief put it this way.", FX(type="quote", text="This is the mother of all deals. Now let's make it the mother of all dividends.", name="Maros Sefcovic", role="EU Trade Commissioner • Brussels")),
   ("Prime Minister Modi set the next target: doubling India-EU trade in five years.", FX(type="quote", text="In addition to doubling our trade over the next five years, this agreement will open up immense new opportunities.", name="Narendra Modi", role="Prime Minister • Brussels", photo=X.format("HZrKFZ9aQAAABpv"))),
   ("Before this deal, a pair of shoes from Agra paid up to seventeen per cent at Europe's border.", FX(type="number", value=17, suffix="%", label="EU duty on Indian footwear", sub="before the agreement", kicker="Then")),
   ("Once it comes into force, that duty falls to zero.", FX(type="number", value=0, **{"from": 17}, suffix="%", label="EU duty on Indian footwear", sub="under the India-EU FTA", kicker="Next")),
   ("Now the race begins, to turn two signatures into orders, factories and jobs.", "mea_bye"),
 ]),
]

if __name__ == "__main__":
    d = feature(4, "india_eu_fta", "India-EU trade deal: the mother of all deals", "VNN Special",
                "A pair of leather shoes made in Agra pays up to seventeen per cent duty at Europe's border. Under a deal signed in Brussels, that duty will fall to zero. In this VNN Special: why India and Europe took nineteen years, what your weaver, fisherman and shoemaker gain, and what India gives in return.",
                CH, MEDIA, youtube={
                    'title': "India-EU Trade Deal Explained: 'Mother of All Deals' – What India Gets, What Europe Gets | VNN Special",
                    'hook': "ZERO DUTY IN EUROPE", 'hook2': 'WHO GAINS • WHAT INDIA GIVES',
                    'first': "India-EU free trade agreement explained: what the 'mother of all deals' signed in Brussels by Piyush Goyal and Maros Sefcovic with PM Modi, Ursula von der Leyen and Antonio Costa means – zero duty for Indian textiles, leather and footwear, cheaper European cars and wine, dairy kept out, jobs and visas for professionals, and when it comes into force.",
                    'tags': ['India EU trade deal', 'India EU FTA', 'India EU free trade agreement explained', 'mother of all deals', 'India EU FTA signed', 'Modi Brussels', 'Piyush Goyal', 'Ursula von der Leyen', 'Antonio Costa', 'Maros Sefcovic', 'EU car tariff India', 'India EU FTA textiles', 'CBAM India', 'India EU trade deal benefits', 'Modi Meloni selfie'],
                    'hashtags': ['#IndiaEUTradeDeal', '#ModiInBrussels', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Business & Economy',
                    'trend_signal': "YouTube search, this week, by views (18 Dec 2026): Brussels / India-EU FTA ≈ 9M in two days – NDTV Profit 'Goyal drops MoU at India-EU FTA signing' 1.74M/1 d; Firstpost Meloni 1.42M/1 d; StudyIQ 743K/15 h; Narendra Modi 'Smiles, hugs … EU leaders in Belgium' 506K/19 h; Indian Express Hindi 424K/1 d; The Chanakya Dialogues 'Mother of All Deals' 346K/18 h; X: #IndiaEUTradeDeal, Brussels 36.8K, Narendra Modi post 770.7K views"})
    d["feature"].update(made="18 Dec 2026", facts_as_of="18 Dec 2026 (FTA signed in Brussels 16 Dec 2026; European Parliament consent pending, vote expected Apr-May 2027; tariff cuts expected mid-2027)", look="special-v3")
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "4_india_eu_fta.json"), "w"), ensure_ascii=False, indent=1)
