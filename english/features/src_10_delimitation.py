"""VNN Special 10 – FIRST "impact story" Special in the new VNN Special programme look (Vijay, 6 Dec 2026: "stories built
like this [Republic World 'Epstein Files: Youngest Survivor …'] – impactful stories, based on facts, available data …
people must be watching interestedly … basis the current trend"; "visuals, videos, images, graphics … world class …
text, banners, facts … USPs"; "played as a separate programme, not with the regular bulletin").

Theme: the Delimitation & women's-reservation package passed by Parliament (Lok Sabha 1 Dec 2026, 363–166; Rajya Sabha
3 Dec 2026, 177–65) – what 815 seats mean for your state, why the South said yes, 272 seats for women, what happens next.
Facts as of 6 Dec 2026 (states begin ratifying 7 Dec: Bihar, Assam, Manipur, Andhra Pradesh).

Trend signal (6 Dec 2026, YouTube search, this week, sorted by views): "Delimitation FRAUD | Why Modi Wants To Redraw India"
19.0M/4 d, "India's Game of Thrones! | How the Delimitation Bill Could Change Who Rules India" (Think School) 5.8M/5 d,
"Delimitation: Why the Fight Over Lok Sabha Seats & Women's Reservation?" (Drishti IAS) 5.4M/3 d, Lok Sabha voting live
4.1M, "10 Unforgettable Moments From Lok Sabha's Historic Delimitation Showdown" 3.0M/4 d. India's biggest story of the week.
Contested topic → told with the official record and numbers, the government's reasons in its own words, and the objections
raised (Congress, Karnataka's Deputy CM) stated fairly; no party attacked.

Format ("impact story", special look): cold-open hook on the vote, 6 acts + 3 official films where the people speak in their
own words (name straps), animated VNN data graphics on every number (special_fx.py), act cards, programme chrome."""
import json
from _lib import ch, feature, film

X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/{}"
MEDIA = {
    # Lok Sabha, 1 Dec 2026: Speaker Om Birla announces the vote, 363 for, 166 against (DD News, 85 s; PM in the House at ~20 s)
    "dd_vote": {"image": V.format("amplify_video/2127754737198247936/vid/avc1/1280x720/nfw2yGonG9EJmEgE.mp4"), "credit": "DD News (X) • Sansad TV file video"},
    # Lok Sabha 1 Dec 2026: the House at the passage (shared by N. Chandrababu Naidu, 33 s; Speaker 0–8 s, House wide 16 s, 31 s)
    "naidu": {"image": V.format("amplify_video/2127798660289429504/vid/avc1/1920x1080/A4dPJYIW3LisCRO2.mp4"), "credit": "N Chandrababu Naidu (X) • Sansad TV file video"},
    # Rajya Sabha 3 Dec 2026: Home Minister Amit Shah replies to the debate (74 s, Sansad TV feed)
    "shah": {"image": V.format("amplify_video/2128401661794328576/vid/avc1/1280x720/YIMun0d6D8s7GCNY.mp4"), "credit": "PTI (X) • Sansad TV file video"},
    # Rajya Sabha 3 Dec 2026: Amit Shah's reply with DD News explainer panel (80 s)
    "dd_shah": {"image": V.format("amplify_video/2128399108117573632/vid/avc1/1280x720/8pVuYOwIe5jRJw7Y.mp4"), "credit": "DD News (X) • Sansad TV file video"},
    # Lok Sabha: Prime Minister Narendra Modi on women's representation (PIB India, 100 s; House 0 s, PM speaking 10–99 s, women MPs 60 s)
    "pm_ls": {"image": V.format("amplify_video/2128119103152181248/vid/avc1/1920x1080/A2b-qictYIdFr7qV.mp4"), "credit": "PIB India (X) • File video"},
    # Prime Minister's message after the Lok Sabha vote, 1 Dec 2026 (vertical, 112 s)
    "pm_msg": {"image": V.format("amplify_video/2127806051341017088/vid/avc1/1080x1920/7joigjTwyNDvkeKL.mp4"), "credit": "Narendra Modi (X) • File video"},
    # institution library (checked 30 Nov): Parliament building, Lok Sabha / Rajya Sabha chambers
    "parl": {"image": V.format("ext_tw_video/1662725039593259008/pu/vid/1270x720/3kwVbaV8qKfQShzn.mp4"), "credit": "Ministry of I&B (X) • File video", "dur": 3, "slow": 2.5},
    "parl_p": {"image": X.format("HYDQBqUaIAAb92F"), "credit": "Lok Sabha Secretariat (X) • File photo"},
    "ls_p": {"image": X.format("HYWYz9naoAAooTM"), "credit": "Sansad TV (X) • File photo"},
    "ls_p2": {"image": X.format("HYDQCthaUAAriwm"), "credit": "Lok Sabha Secretariat (X) • File photo"},
    "rs_v": {"image": V.format("amplify_video/2084921200200036352/vid/avc1/1920x1080/gy-3hndIYeEDpun-.mp4"), "credit": "Sansad TV (X) • File video", "dur": 4},
    # Karnataka Deputy CM D.K. Shivakumar's card, 1 Dec 2026 ('Similar population. Unequal increase in seats.')
    # CMO Odisha (X) 10 Dec 2026: Odisha Assembly ratifies; V D Satheesan (X) 10 Dec 2026: Kerala CM's card (research desk, common/research/2026-12-10-amendment-132-14-states.md)
    "odisha": {"image": X.format("HZKIIFNaMAAKAa2"), "credit": "CMO Odisha (X) • File photo"},
    "satheesan": {"image": X.format("HZKsQNtacAAtHlo"), "credit": "V D Satheesan (X) • File photo", "textimg": True},
    "dks": {"image": X.format("HYcwuSUa0AAFcDc"), "credit": "DK Shivakumar (X) • File photo", "textimg": True},
}

def FX(**k): return {"fx": k}

S_VOTE = ("Sansad TV (X) / DD News (X) 1 Dec 2026 (Lok Sabha: 363 for, 166 against, Constitution (132nd Amendment) Bill) ; Outlook 4 Dec "
          "2026 (Rajya Sabha 3 Dec: 177–65, all 242 present voted; Lok Sabha 363–166; April 131st Amendment Bill failed 298–230) ; "
          "delimitation.in 5 Dec 2026 (two-thirds needed: 353 of 529 in Lok Sabha, 162 of 242 in Rajya Sabha)")
S_HIST = ("PIB 1 Dec 2026, Amit Shah in Lok Sabha (489 seats in 1952; seats frozen on the 1971 Census; population about 140 crore today) ; "
          "Census of India 1971 (548 million) ; Lok Sabha strength 543 since the 1976 freeze (42nd Amendment) – PRS / Outlook")
S_APRIL = ("Wikipedia 'Constitution (131st Amendment) Bill, 2026' (introduced 16 Apr, failed 17 Apr 2026, 298–230) ; Open magazine 2 Dec 2026 "
           "(M.K. Stalin: the April bill lacked the safeguards, 'we defeated it'; DMK's 22 MPs voted for the December bills; Tamil Nadu's "
           "7.18% share protected; 1971-based distribution frozen till 2051) ; Tribune 2025 (Tamil Nadu all-party meet sought the 1971 basis)")
S_FORMULA = ("PIB 1 Dec 2026 (Amit Shah, Lok Sabha: every State +50%, 'no change in the proportionate strength of any State', Odisha 21 → 32 "
             "after rounding, 'no state needs to have any apprehension that its number of seats would be reduced') ; PIB 3 Dec 2026 (Rajya Sabha "
             "reply: Lok Sabha ceiling 850; assemblies 500 → 650; 1971 ratios frozen till 2051; 'no reduction in the number of seats for the "
             "southern states and the smaller states') ; Nirmala Sitharaman Office (X) 2 Dec 2026 ('every state's seats go up by the same 50 "
             "per cent … frozen until 2051. No state is losing') ; delimitation.in / oquilia.com Dec 2026 (state table; 543 × 1.5 = 814.5, "
             "government projection about 816; UP 80→120, Maharashtra 48→72, West Bengal 42→63, Bihar 40→60, Tamil Nadu 39→59, Karnataka "
             "28→42, Kerala 20→30)")
S_SOUTH = ("Open magazine 2 Dec 2026 (Stalin: 'DMK has fought! Tamil Nadu has won!', two written assurances) ; M.K. Stalin (X) 1 Dec 2026 ; "
           "DK Shivakumar (X) 1 Dec 2026 (Karnataka 6.51 crore people 28→42, Tamil Nadu 7.76 crore 39→59: 'Can such an unequal allocation be "
           "considered fair representation?') ; INC (X) 30 Nov 2026 ('We have always supported 33% reservation for women' … bills "
           "'anti-democratic') ; Outlook 4 Dec 2026 (Kharge: no consensus, wrote to the PM four times seeking an all-party meeting)")
S_WOMEN = ("PIB 1 Dec 2026 (Amit Shah: women's representation about 9% on average since Independence; 33% secured; about 275 women MPs) ; "
           "delimitation.in (about 272 seats = one-third of about 815) ; PRS Legislative Research 2024 (74 women elected to the 18th Lok Sabha, "
           "13.6%) ; PIB 3 Dec 2026 (history: 1996 Deve Gowda Bill, 1998 Vajpayee Bill, 2010 passed Rajya Sabha, 2023 Nari Shakti Vandan "
           "Adhiniyam) ; Outlook 4 Dec 2026 (Sitharaman: waiting for a fresh census would delay the women's quota; 2011 Census basis)")
S_NEXT = ("Outlook 4 Dec 2026 (at least half of the state legislatures must ratify, then the President's assent) ; The Daily Jagran / The "
          "Federal 5–6 Dec 2026 (Bihar, Assam, Manipur and Andhra Pradesh sittings on 7 Dec; Bihar CM Samrat Choudhary: Bihar to be the "
          "first state to ratify) ; SCC Online 2 Dec 2026 (Delimitation Commission chaired by a serving/retired Supreme Court judge; public "
          "objections invited; orders cannot be challenged in court) ; delimitation.in (14 of 28 states needed; government aims at the "
          "2029 general election) ; common/research/2026-12-10-amendment-132-14-states.md (14 of 28 ratified by 10 Dec: Bihar, Assam, Andhra Pradesh, Madhya Pradesh, Manipur, Maharashtra, Arunachal Pradesh, Meghalaya, Mizoram, Chhattisgarh, Odisha, West Bengal, Uttarakhand, Gujarat; Kerala rejected) – The Meghalayan Express/PTI 10 Dec 2026, Udayavani 10 Dec 2026, ETV Bharat, ThePrint ; CMO Odisha (X) 10 Dec 2026")

CH = [
 film("New Delhi", "The moment: 363 to 166", "The moment the Lok Sabha voted, as Speaker Om Birla announced the result.", "dd_vote", 0, 34,
      "This official video shows Speaker Om Birla announcing the Lok Sabha vote.", S_VOTE, tag="IN THEIR OWN WORDS",
      speaker={"name": "Om Birla", "role": "Speaker, Lok Sabha • 1 December 2026"}),
 ch("PARLIAMENT", "New Delhi", "543: the number frozen for fifty years", "Act one. Five hundred and forty-three: the number frozen for fifty years.",
    "543", "Lok Sabha seats since 1976", ["489 seats in 1952", "Frozen on 1971 Census", "140 crore people today"], S_HIST + " ; " + S_VOTE, [
   ("Walk into the Lok Sabha today, and you will count five hundred and forty-three seats.", "ls_p"),
   ("That number has not changed for half a century.", FX(type="number", value=543, **{"from": 489}, label="Lok Sabha seats", sub="unchanged for 50 years", kicker="Since 1976")),
   ("In nineteen fifty-two, India's first Lok Sabha had four hundred and eighty-nine seats.", "parl_p"),
   ("Then, in the nineteen seventies, the seats were frozen on the census of nineteen seventy-one.", FX(type="timeline", title="How the seats were frozen", items=[["1952", "First Lok Sabha: 489 seats"], ["1971", "The census used for seats"], ["1976", "Seats frozen at 543"], ["2001", "Freeze extended to 2026"], ["2026", "Parliament votes to expand"]], active=5)),
   ("The idea was to reward states that brought their birth rates down, not punish them.", "ls_p2"),
   ("In two thousand and one, Parliament extended the freeze until after twenty twenty-six.", ("parl", 0)),
   ("Back then, India had about fifty-five crore people.", FX(type="versus", title="India's population", left=["55 CR", "1971"], right=["140 CR", "TODAY"], note="seats frozen on the 1971 count")),
   ("Today, we are about one hundred and forty crore.", ("parl", 0)),
   ("So one MP now speaks for about twenty-six lakh people, more than twice as many as in nineteen seventy-one.", FX(type="number", value=26, suffix=" LAKH", label="people per Lok Sabha MP", sub="about 140 crore people ÷ 543 seats")),
   ("Why not simply add seats by population?", "ls_p2"),
   ("Because the states that controlled their population, mostly in the South, would lose their voice to the states that grew faster.", ("dd_shah", 30)),
   ("That fear sat at the heart of this debate.", ("rs_v", 0)),
   ("In April, the government tried to change the numbers, and failed.", FX(type="number", value=298, **{"from": 0}, label="votes in April", sub="short of the two-thirds needed • 230 against", kicker="17 April 2026")),
 ]),
 ch("PARLIAMENT", "Chennai, Tamil Nadu", "The fear in the South", "Act two. The fear in the South.",
    "298–230", "the April vote that failed", ["April bill defeated", "South feared losing seats", "DMK voted against"], S_APRIL, [
   ("Seventeenth of April, twenty twenty-six.", ("naidu", 16)),
   ("The first Constitution amendment for women's reservation and delimitation came to a vote in the Lok Sabha.", "ls_p"),
   ("It won two hundred and ninety-eight votes, with two hundred and thirty against.", FX(type="versus", title="17 April 2026: the first attempt", left=["298", "FOR"], right=["230", "AGAINST"], note="a constitutional amendment needs two-thirds of members voting")),
   ("That is a majority, but not the two-thirds a change to the Constitution needs.", ("naidu", 31)),
   ("The bill fell.", "parl_p"),
   ("Among those who voted against it was the DMK, from Tamil Nadu.", ("dd_shah", 10)),
   ("Its president, M K Stalin, later explained why.", FX(type="quote", text="Because this was not present in the bill brought in April, we defeated it.", name="M. K. Stalin", role="DMK president, on the April bill")),
   ("The April bill, he said, did not promise that Tamil Nadu's share of seats would be protected.", FX(type="number", value=7.18, dec=2, suffix="%", label="Tamil Nadu's share of Lok Sabha seats", sub="the share the South wanted written in")),
   ("Southern states had cut their birth rates for decades.", ("dd_shah", 50)),
   ("Tamil Nadu's all-party meeting had demanded that the nineteen seventy-one census stay the basis for thirty more years.", "parl_p"),
   ("They did not want to be punished for it.", "ls_p2"),
   ("For seven months, the bill went nowhere.", ("rs_v", 0)),
   ("Then the government came back with a new formula.", FX(type="title", kicker="November 2026", text="A new formula")),
 ]),
 ch("PARLIAMENT", "New Delhi", "Fifty percent for everyone", "Act three. Fifty percent for everyone.",
    "+50%", "seats for every state", ["Every state +50%", "Shares frozen till 2051", "Ceiling: 850 seats"], S_FORMULA, [
   ("The new idea was simple.", "parl_p"),
   ("Instead of moving seats from one state to another, every state gets fifty percent more.", FX(type="number", value=50, suffix="%", label="more seats for every state", kicker="The new formula")),
   ("Uttar Pradesh goes from eighty to one hundred and twenty.", FX(type="bars", title="Your state's Lok Sabha seats", rows=[["Uttar Pradesh", 80, 120], ["Maharashtra", 48, 72], ["West Bengal", 42, 63], ["Bihar", 40, 60], ["Tamil Nadu", 39, 59], ["Karnataka", 28, 42], ["Kerala", 20, 30]], note="Government projection • final numbers set by the Delimitation Commission")),
   ("Tamil Nadu goes from thirty-nine to fifty-nine, Karnataka from twenty-eight to forty-two, and Kerala from twenty to thirty.", FX(type="bars", title="The South's seats", rows=[["Tamil Nadu", 39, 59], ["Andhra Pradesh", 25, 38], ["Karnataka", 28, 42], ["Kerala", 20, 30], ["Telangana", 17, 26]], note="Government projection • every state's share stays the same")),
   ("Each state's share of the House stays exactly where it is, frozen on the nineteen seventy-one ratio until twenty fifty-one.", FX(type="timeline", title="What is frozen, and until when", items=[["1971", "Census ratio between states"], ["2026", "Every state +50%"], ["2029", "First election on the new map"], ["2051", "Next readjustment"]], active=2)),
   ("The Lok Sabha would grow to about eight hundred and fifteen seats, with a ceiling of eight hundred and fifty.", FX(type="number", value=815, **{"from": 543}, label="Lok Sabha seats", sub="about 815 after rounding • ceiling 850", kicker="The new House")),
   ("Fifty percent of an odd number, like Tamil Nadu's thirty-nine, leaves half a seat, so the final total depends on rounding.", ("dd_shah", 20)),
   ("Seats reserved for Scheduled Castes and Scheduled Tribes also rise by fifty percent.", "ls_p2"),
   ("State assemblies grow by half too, with their ceiling raised from five hundred to six hundred and fifty.", FX(type="versus", title="Largest assembly allowed", left=["500", "TODAY"], right=["650", "NEW CEILING"])),
   ("Home Minister Amit Shah gave the House an example.", ("dd_shah", 0)),
   ("Odisha's twenty-one seats would become thirty-two after rounding.", FX(type="versus", title="Odisha's Lok Sabha seats", left=["21", "TODAY"], right=["32", "AFTER ROUNDING"])),
   ("He told members that no state needs to fear that its seats will be reduced in any way.", FX(type="quote", text="No state needs to have any apprehension that its number of seats would be reduced in any way.", name="Amit Shah", role="Union Home Minister • Lok Sabha, 1 December 2026")),
   ("Here he is in the Rajya Sabha.", ("shah", 2)),
 ]),
 film("New Delhi", "Amit Shah in the Rajya Sabha", "Home Minister Amit Shah, replying to the debate in the Rajya Sabha.", "shah", 0, 70,
      "This official video shows Home Minister Amit Shah replying to the debate in the Rajya Sabha.", S_FORMULA, tag="IN THEIR OWN WORDS",
      speaker={"name": "Amit Shah", "role": "Union Home Minister • Rajya Sabha, 3 December 2026"}),
 ch("PARLIAMENT", "Chennai, Tamil Nadu", "Why the South said yes", "Act four. Why the South said yes.",
    "363–166", "Lok Sabha vote, 1 December", ["DMK's 22 MPs voted yes", "Rajya Sabha: 177–65", "Opposition objections"], S_SOUTH + " ; " + S_VOTE, [
   ("First of December.", ("naidu", 0)),
   ("This time, the DMK's twenty-two MPs voted yes.", "ls_p"),
   ("Stalin said his party had two written assurances: Tamil Nadu's share would not fall, and the seat ratio would stay frozen.", FX(type="quote", text="DMK has fought! Tamil Nadu has won!", name="M. K. Stalin", role="DMK president • 1 December 2026")),
   ("Not everyone was convinced.", "dks"),
   ("Karnataka's Deputy Chief Minister, D K Shivakumar, pointed out that Karnataka and Tamil Nadu have similar populations, yet Tamil Nadu gains twenty seats and Karnataka fourteen.", ("dks", None)),
   ("The Congress said it has always supported women's reservation, but called these bills anti-democratic.", ("dd_shah", 40)),
   ("Its president, Mallikarjun Kharge, said he had written to the Prime Minister four times asking for an all-party meeting.", ("rs_v", 0)),
   ("The Home Minister replied that the Congress had skipped the talks the government called.", ("dd_shah", 60)),
   ("When the votes were counted, three hundred and sixty-three members said yes, and one hundred and sixty-six said no.", FX(type="versus", title="Lok Sabha, 1 December 2026", left=["166", "AGAINST"], right=["363", "FOR"], note="two-thirds of 529 voting = 353 needed")),
   ("The bar was three hundred and fifty-three, so the yes side cleared it by ten votes.", ("naidu", 16)),
   ("Two days later, the Rajya Sabha agreed, by one hundred and seventy-seven to sixty-five.", FX(type="versus", title="Rajya Sabha, 3 December 2026", left=["65", "AGAINST"], right=["177", "FOR"], note="two-thirds of 242 voting = 162 needed")),
   ("For the Prime Minister, it was about something bigger than seats.", ("pm_ls", 0)),
 ]),
 film("New Delhi", "The Prime Minister in the Lok Sabha", "Prime Minister Narendra Modi on women's representation, in the Lok Sabha.", "pm_ls", 10, 85,
      "This official video shows Prime Minister Narendra Modi speaking in the Lok Sabha.", S_WOMEN, tag="IN THEIR OWN WORDS",
      speaker={"name": "Narendra Modi", "role": "Prime Minister • Lok Sabha"}),
 ch("PARLIAMENT", "New Delhi", "One in three: the women's seats", "Act five. One in three: the women's seats.",
    "33%", "of seats reserved for women", ["About 272 seats for women", "74 women MPs today", "Waiting since 1996"], S_WOMEN, [
   ("Here is the part of this law that will change who you see in Parliament.", ("pm_ls", 60)),
   ("One in every three seats will be reserved for women.", FX(type="ring", value=33, suffix="%", label="of all seats reserved for women", sub="Lok Sabha and every state assembly", kicker="Women's reservation")),
   ("Today, the Lok Sabha has seventy-four women MPs.", FX(type="versus", title="Women in the Lok Sabha", left=["74", "ELECTED IN 2024"], right=["272", "SEATS RESERVED"], note="one-third of about 815 seats")),
   ("After this change, there will be at least two hundred and seventy women.", "ls_p2"),
   ("The Home Minister told Parliament that women have held only about nine percent of seats, on average, since Independence.", FX(type="number", value=9, suffix="%", label="women MPs, average since 1952", sub="as cited in Parliament")),
   ("And the idea is not new.", "parl_p"),
   ("Since nineteen ninety-two, one-third of seats in panchayats and city councils have been reserved for women.", FX(type="number", value=33, suffix="%", label="of panchayat seats for women", sub="since the 73rd and 74th Amendments, 1992", kicker="Already in villages")),
   ("Lakhs of women already lead village councils across India.", ("pm_ls", 60)),
   ("Bills for women's reservation came in nineteen ninety-six, in nineteen ninety-eight, and again in two thousand and ten, when the Rajya Sabha passed one.", FX(type="timeline", title="Thirty years of trying", items=[["1996", "First bill introduced"], ["1998", "Bill introduced again"], ["2010", "Rajya Sabha passes a bill"], ["2023", "Nari Shakti law passed"], ["2026", "Linked to delimitation"]], active=5)),
   ("In twenty twenty-three, Parliament finally passed the Nari Shakti Vandan law.", ("pm_msg", 10)),
   ("But it could only start after a new delimitation.", ("pm_msg", 40)),
   ("That is why the government chose the twenty eleven census, which is already published, instead of waiting for Census twenty twenty-seven.", FX(type="timeline", title="Why the 2011 Census", items=[["2011", "Last published census"], ["2027", "New census: data later"], ["2029", "Target: women's quota in force"]], active=1)),
   ("Finance Minister Nirmala Sitharaman said waiting for a fresh census would only delay women's reservation again.", ("rs_v", 0)),
   ("After the Lok Sabha vote, the Prime Minister recorded this message.", ("pm_msg", 2)),
 ]),
 film("New Delhi", "The Prime Minister's message after the vote", "Prime Minister Narendra Modi's message after the Lok Sabha vote.", "pm_msg", 0, 75,
      "This official video shows Prime Minister Narendra Modi's message after the Lok Sabha vote.", S_WOMEN, tag="IN THEIR OWN WORDS",
      speaker={"name": "Narendra Modi", "role": "Prime Minister • message after the Lok Sabha vote"}),
 ch("PARLIAMENT", "Patna, Bihar", "What happens next, and what it means for you", "Act six. What happens next, and what it means for you.",
    "14 of 28", "states have ratified", ["14 states said yes", "Kerala said no", "Next: the President"], S_NEXT + " ; " + S_FORMULA, [
   ("The law is not done yet.", "parl_p"),
   ("At least fourteen of India's twenty-eight state assemblies had to approve it, and that mark has now been reached.", FX(type="number", value=14, **{"from": 0}, label="state assemblies have ratified", sub="of 28 needed: 14 • reached on 10 December 2026", kicker="Ratified")),
   ("Bihar, Assam, Manipur and Andhra Pradesh voted first, on the seventh of December, and on the tenth, Gujarat became the fourteenth state to say yes.", FX(type="timeline", title="The road to 2029", items=[["17 Apr", "First bill fails, 298–230"], ["1 Dec", "Lok Sabha: 363–166"], ["3 Dec", "Rajya Sabha: 177–65"], ["7 Dec", "First states vote"], ["10 Dec", "14 states ratify"], ["Next", "The President"], ["2029", "Target: first election"]], active=4)),
   ("Kerala's Assembly became the first to reject it, and its Chief Minister, V D Satheesan, called it anti-federal.", "satheesan"),
   ("Then a Delimitation Commission, led by a Supreme Court judge, will redraw every constituency in India.", ("parl", 0)),
   ("Your assembly constituency will be redrawn too.", "ls_p"),
   ("It must invite objections from the public before its maps become final, and its orders cannot be challenged in court.", "parl_p"),
   ("So what does this mean for you?", ("naidu", 31)),
   ("Your constituency will probably be smaller, so your MP will speak for fewer people.", FX(type="versus", title="People per Lok Sabha MP", left=["26 L", "TODAY"], right=["17 L", "AFTER"], note="about 140 crore people ÷ 543 vs ÷ about 815 seats")),
   ("There is a one in three chance that your seat will be reserved for a woman.", FX(type="ring", value=33, suffix="%", label="chance your seat is reserved for a woman", sub="seats are rotated between elections")),
   ("And your state keeps the same share of power it has today, until twenty fifty-one.", FX(type="bars", title="Same share, more seats", rows=[["Uttar Pradesh", 80, 120], ["Tamil Nadu", 39, 59], ["Kerala", 20, 30], ["Assam", 14, 21], ["Punjab", 13, 20]], note="Government projection • shares frozen on the 1971 ratio until 2051")),
   ("The government's target is the twenty twenty-nine general election.", ("ls_p2", None)),
   ("Three hundred and sixty-three to one hundred and sixty-six was the vote that started it.", FX(type="versus", title="It started with one vote", left=["166", "AGAINST"], right=["363", "FOR"])),
   ("The map of India's democracy is about to be redrawn, and the next step is the President's assent.", ("rs_v", 0)),
 ]),
]

if __name__ == "__main__":
    d = feature(10, "delimitation", "815 seats: the new map of India's Parliament", "VNN Special",
            "Three hundred and sixty-three votes to one hundred and sixty-six. With that, India decided to make its Parliament fifty percent bigger, and to give one in every three seats to women. In this VNN Special: your state's new seats, why the South finally said yes, and what happens next.",
            CH, MEDIA, youtube={
                'title': "Delimitation Bill Explained: 815 Seats, 33% for Women – What Changes for Your State | VNN Special",
                'hook': "YOUR STATE'S NEW SEATS", 'hook2': '543 → 815',
                'first': "Delimitation Bill 2026 explained: Parliament passed the Constitution (132nd Amendment) and Delimitation (Second) Bills – Lok Sabha 363–166, Rajya Sabha 177–65. Every state gets 50% more seats (about 815 Lok Sabha seats), shares frozen till 2051, and one-third of seats reserved for women.",
                'tags': ['Delimitation Bill', 'Delimitation Bill 2026', 'Delimitation explained', 'Constitution 132nd Amendment', 'women reservation bill', '33% women reservation', 'Lok Sabha seats state wise', '815 Lok Sabha seats', 'delimitation Tamil Nadu', 'delimitation South India', 'Amit Shah delimitation', 'DMK delimitation', 'Nari Shakti Vandan Adhiniyam', 'Lok Sabha 850 seats', 'delimitation ratification states'],
                'hashtags': ['#Delimitation', '#WomensReservation', '#VNNSpecial'],
                'playlist': 'VNN Specials', 'playlist2': 'India',
                'trend_signal': "YouTube search, this week, by views: 'Delimitation FRAUD | Why Modi Wants To Redraw India' 19.0M/4 d; Think School 'India's Game of Thrones! How the Delimitation Bill Could Change Who Rules India' 5.8M/5 d; Drishti IAS 'Delimitation: Why the Fight Over Lok Sabha Seats & Women's Reservation?' 5.4M/3 d; Lok Sabha vote live 4.1M"})
    d["feature"].update(made="6 Dec 2026", facts_as_of="11 Dec 2026 (Parliament passed 1 and 3 Dec 2026; 14 of 28 states ratified by 10 Dec, Kerala rejected; President's assent pending)", look="special-v3")
    json.dump(d, open(__file__.replace("src_10_delimitation.py", "10_delimitation.json"), "w"), ensure_ascii=False, indent=1)
