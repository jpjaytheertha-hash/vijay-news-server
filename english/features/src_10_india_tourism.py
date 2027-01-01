"""VNN Special 10 - India Tourism, state by state (Vijay, 1 Jan 2027 10:23: "one special around India tourism, considering all
that tourism videos I shared for all states ... go live today"; 10:25: "download all state wise tourism videos, check X handles").
Every clip is an OFFICIAL video from a state tourism department / ministry account on X (file video, credited to the owner).
Facts = the official post texts plus a few checked background facts (UNESCO Sundarbans 1987, Statue of Unity 182 m / 31 Oct 2018,
Sharavathi ~128 km / Jog Falls 253 m, Bhojeshwar lingam ~2.3 m / 11th century / ~28 km from Bhopal, Khonoma sanctuary 1998).
Facts as of 1 Jan 2027. Not used: Goa (festival posters), Telangana (year review montage), Tripura (ramp show), Maharashtra (tourist's
own captions), J&K Gulmarg (478 px), UP/Odisha/Assam/Himachal/Andhra (no recent official video found)."""
import json
from _lib import ch, feature

U = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/common/media/2026-12-31/{}"
def m(f, owner): return {"image": U.format(f), "credit": owner + " (X) • File video"}
MEDIA = {
    "shiv": m("karnatakaworld_shivagange_sunrise.mp4", "Karnataka Tourism"),
    "hon": m("karnatakaworld_honnavara_sharavathi.mp4", "Karnataka Tourism"),
    "sun": m("tourismbengal_sundarbans.mp4", "West Bengal Tourism"),
    "lon": m("rajtourism_longewala_last_road.mp4", "Rajasthan Tourism"),
    "lad": m("ladakhtourism_2026_review.mp4", "Ladakh Tourism"),
    "jh": m("visitjharkhand_shades_of_jharkhand.mp4", "Jharkhand Tourism"),
    "bho": m("mptourism_bhojeshwar_temple.mp4", "Madhya Pradesh Tourism"),
    "mp": m("mptourism_new_year_2027_film.mp4", "Madhya Pradesh Tourism"),
    "roh": m("defcc_rohtas_eco_tourism.mp4", "Dept of Environment, Forest & Climate Change, Bihar"),
    "bih": m("tourismbihargov_mahavir_mandir_patna.mp4", "Bihar Tourism"),
    "dev": m("jalshakti_devprayag_confluence.mp4", "Ministry of Jal Shakti"),
    "sou": m("sou_ekta_nagar_stay.mp4", "Statue of Unity"),
    "guj": m("gujarattourism_new_year_2027.mp4", "Gujarat Tourism"),
    "kho": m("tourismgoi_khonoma_green_village.mp4", "Ministry of Tourism"),
    "tn": m("tntourism_mamallapuram_dance_fest.mp4", "Tamil Nadu Tourism"),
    "har": m("haryanatourism_surajkund_40th.mp4", "Haryana Tourism"),
    "ker": m("keralatourism_christmas_lights.mp4", "Kerala Tourism"),
}
def FX(**k): return {"fx": k}
def S(*rows): return [(r[0], r[1] if isinstance(r[1], dict) else (r[1], r[2])) for r in rows]
SRC = "Official X post of the state tourism department ; "

CH = [
 ch("TOURISM", "India", "India, state by state", "Act one. India, state by state.", "13", "places", ["Official videos", "State tourism handles", "One special"], SRC + "Ministry of Tourism", S(
  ("Today, a journey through India, one state at a time.", "hon", 1),
  ("Every video you will see comes from an official tourism account of a state or the Ministry of Tourism.", "sun", 5),
  ("From a river meeting the sea in Karnataka, to the last road in Rajasthan.", "lon", 2),
  ("From the mountains of Ladakh, to the mangroves of West Bengal.", "lad", 8),
  ("From a green village in Nagaland, to a temple in Madhya Pradesh that was never finished.", "kho", 3),
  ("Thirteen places, thirteen official videos, one VNN Special.", FX(type="title", kicker="VNN Special", text="13 places • 13 official videos")),
 )),
 ch("KARNATAKA", "Karnataka", "Karnataka: cloud, hill and river", "Act two. Karnataka.", "128 KM", "Sharavathi river", ["Shivagange sunrise", "Honnavara river mouth", "Jog Falls 253 m"], SRC + "Karnataka Tourism ; IISc Western Ghats river study", S(
  ("We begin at home, in Karnataka.", "shiv", 0),
  ("Karnataka Tourism shows Shivagange at sunrise, golden light over a sea of cloud, with the hill rising above it.", "shiv", 5),
  ("The post calls it a sunrise trek, with hills above the clouds.", "shiv", 13),
  ("On the coast, the Sharavathi river flows from the Western Ghats into the Arabian Sea at Honnavara.", "hon", 3),
  ("Karnataka Tourism describes backwaters, wide coastal landscapes and a haven for seabirds.", "hon", 22),
  ("Seabirds gather on the sand where the river meets the sea.", "hon", 30),
  ("The river runs about one hundred and twenty-eight kilometres, and on the way it forms Jog Falls, which drops two hundred and fifty-three metres.", FX(type="number", value=128, suffix=" KM", label="Sharavathi river", sub="Jog Falls drops 253 m")),
  ("Karnataka Tourism's line for the place: nature flows at its own pace.", "hon", 38),
 )),
 ch("WEST BENGAL", "Sundarbans", "West Bengal: the Sundarbans", "Act three. West Bengal, the Sundarbans.", "1987", "UNESCO World Heritage", ["Royal Bengal Tiger", "Largest mangrove forest", "UNESCO site"], SRC + "West Bengal Tourism ; UNESCO ; IUCN", S(
  ("In West Bengal, the Sundarbans.", "sun", 1),
  ("West Bengal Tourism calls it a world of its own, where the Royal Bengal Tiger roams free.", "sun", 5),
  ("Rivers meet ancient forests here, and mangroves stretch as far as the eye can see.", "sun", 22),
  ("The Indian Sundarbans National Park is a UNESCO World Heritage Site, inscribed in nineteen eighty-seven.", FX(type="title", kicker="UNESCO World Heritage • 1987", text="Sundarbans National Park")),
  ("The Sundarbans is the largest mangrove forest in the world, and the only mangrove habitat where tigers live.", "sun", 33),
  ("West Bengal Tourism says communities here live in harmony with nature, and that every ecosystem matters.", "sun", 12),
  ("The official video shows visitors travelling by boat through the waterways.", "sun", 37),
 )),
 ch("RAJASTHAN", "Longewala", "Rajasthan: India's last road", "Act four. Rajasthan, the last road.", "JAISALMER", "border tourism", ["Longewala", "Border tourism", "Rajasthan Tourism"], SRC + "Rajasthan Tourism", S(
  ("Now to the western edge of Rajasthan.", "lon", 1),
  ("Longewala, in Jaisalmer district, is promoted by Rajasthan Tourism as a destination for border tourism.", "lon", 3),
  ("Rajasthan Tourism calls the road there India's last road.", "lon", 5),
  ("The department says a journey there offers landscapes, history and stories of courage that define our borders.", "lon", 7),
  ("It invites visitors to explore the frontier and its legacy.", "lon", 9),
 )),
 ch("LADAKH", "Ladakh", "Ladakh: three hundred and sixty-five days", "Act five. Ladakh.", "365", "days of Ladakh", ["Year in review", "Himalayan landscapes", "Ladakh Tourism"], SRC + "Ladakh Tourism", S(
  ("In Ladakh, the tourism department looked back on its year.", "lad", 1),
  ("Its video follows twenty twenty-six from the first light over the mountains to a Himalayan sunset.", "lad", 6),
  ("The film moves through peaks, rivers and old landmarks.", "lad", 14),
  ("Ladakh Tourism says the year gave three hundred and sixty-five days of landscapes, encounters and timeless traditions.", FX(type="number", value=365, suffix=" DAYS", label="of Ladakh in 2026", sub="Ladakh Tourism year in review")),
  ("Its message for twenty twenty-seven is simple: there is more to discover.", "lad", 30),
 )),
 ch("JHARKHAND", "Jharkhand", "Jharkhand: many shades", "Act six. Jharkhand.", "2027", "Dekho Hamara Jharkhand", ["Waterfalls", "Green hills", "Tribal heritage"], SRC + "Jharkhand Tourism", S(
  ("Jharkhand Tourism has its own invitation.", "jh", 1),
  ("Its film shows waterfalls, green hills and misty mountains.", "jh", 6),
  ("The department also points to rich tribal heritage, vibrant festivals and warm hospitality.", "jh", 12),
  ("Aerial shots follow towns, valleys and forest.", "jh", 18),
  ("Its line: come, discover the many shades of Jharkhand.", "jh", 24),
 )),
 ch("MADHYA PRADESH", "Bhojpur", "Madhya Pradesh: the temple that was never finished", "Act seven. Madhya Pradesh.", "11TH C.", "Bhojeshwar Temple", ["Paramara king Bhoja", "Shiva lingam 2.3 m", "28 km from Bhopal"], SRC + "Madhya Pradesh Tourism ; UNESCO tentative list ; Incredible India", S(
  ("In Madhya Pradesh, Bhojeshwar Temple rises above the quiet village of Bhojpur.", "bho", 3),
  ("It is known for a massive Shiva lingam, about two point three metres tall.", FX(type="title", kicker="Bhojeshwar Temple", text="Lingam about 2.3 m • 11th century")),
  ("It was built in the eleventh century under the Paramara king Bhoja, and it was never finished.", "bho", 9),
  ("Bhojpur is about twenty-eight kilometres from Bhopal.", "bho", 11),
  ("Madhya Pradesh Tourism's New Year film invites you to historic towns, sacred places, wildlife and regional flavours.", "mp", 3),
  ("Its message for twenty twenty-seven: take the roads less travelled.", "mp", 14),
 )),
 ch("BIHAR", "Rohtas", "Bihar: Rohtas and Patna", "Act eight. Bihar.", "ROHTAS", "eco-tourism", ["Hills and waterfalls", "Green valleys", "Natural heritage"], SRC + "Bihar Dept of Environment, Forest and Climate Change ; Bihar Tourism", S(
  ("In Bihar, the forest department invites visitors to Rohtas.", "roh", 2),
  ("Its eco-tourism spots include hills, waterfalls and green valleys.", "roh", 8),
  ("Aerial shots show a forest plateau, a gorge with a waterfall, and a reservoir with a boat.", "roh", 14),
  ("The department calls it part of Bihar's natural heritage.", "roh", 22),
  ("On New Year's morning, Bihar Tourism also invited devotees to Mahavir Mandir in Patna.", "bih", 2),
 )),
 ch("UTTARAKHAND", "Devprayag", "Uttarakhand: where the Ganga is born", "Act nine. Uttarakhand, Devprayag.", "2 RIVERS", "one Ganga", ["Bhagirathi and Alaknanda", "Garhwal Himalayas", "Panch Prayag"], SRC + "Ministry of Jal Shakti", S(
  ("In Uttarakhand, Devprayag is where two rivers meet to form the holy Ganga.", "dev", 2),
  ("The Bhagirathi and the Alaknanda join here, in the Garhwal Himalayas.", "dev", 10),
  ("It is one of the revered Panch Prayag, the sacred confluences.", "dev", 18),
  ("The Ministry of Jal Shakti calls it a blend of natural splendour, spiritual significance and rich heritage.", "dev", 26),
  ("The official aerial video follows the confluence from above.", "dev", 34),
 )),
 ch("GUJARAT", "Ekta Nagar", "Gujarat: one day is not enough", "Act ten. Gujarat.", "182 M", "Statue of Unity", ["Ekta Nagar", "Three day stay", "Inaugurated 2018"], SRC + "Statue of Unity ; Gujarat Tourism ; Incredible India", S(
  ("Gujarat is asking visitors to stay longer.", "sou", 2),
  ("The Statue of Unity's official account says one day is not enough for Ekta Nagar.", "sou", 6),
  ("The statue is one hundred and eighty-two metres tall, and was inaugurated on the thirty-first of October, twenty eighteen.", FX(type="number", value=182, suffix=" M", label="Statue of Unity", sub="Inaugurated 31 October 2018")),
  ("Visitors are invited to choose a stay and plan a three day getaway of attractions, culture, nature and adventure.", "sou", 30),
  ("Gujarat Tourism's New Year film promises more travel, adventure and festivals in twenty twenty-seven.", "guj", 3),
  ("It ranges from temples and old streets to the sea.", "guj", 12),
 )),
 ch("NAGALAND", "Khonoma", "Nagaland: India's first green village", "Act eleven. Nagaland, Khonoma.", "1998", "sanctuary created", ["Community-led", "Tragopan sanctuary", "Hunting banned"], SRC + "Ministry of Tourism ; Incredible India", S(
  ("In Nagaland, Khonoma is known as India's first green village.", "kho", 1),
  ("The Ministry of Tourism says it is recognised for community-led efforts to protect nature and conserve its forests.", "kho", 5),
  ("The film shows cloud over the hills, a village path, terraced fields and a stone gate.", "kho", 9),
  ("In nineteen ninety-eight, the village council created the Khonoma Nature Conservation and Tragopan Sanctuary.", FX(type="title", kicker="Khonoma sanctuary created", text="1998 • Hunting banned")),
  ("Hunting was banned there, and the sanctuary protects the Blyth's tragopan, Nagaland's state bird.", "kho", 14),
 )),
 ch("TAMIL NADU", "Mamallapuram", "Tamil Nadu: a dance festival at the Shore Temple", "Act twelve. Tamil Nadu.", "DAY 13", "Indian Dance Festival", ["Shore Temple", "Mamallapuram", "Twenty twenty-six"], SRC + "Tamil Nadu Tourism", S(
  ("In Tamil Nadu, the Shore Temple at Mamallapuram became a stage.", "tn", 3),
  ("Tamil Nadu Tourism reports day thirteen of the Indian Dance Festival twenty twenty-six.", "tn", 8),
  ("It calls the evening a celebration of rhythm, expressions and cultural traditions.", "tn", 20),
  ("The performances were set against the timeless backdrop of the Shore Temple.", "tn", 35),
 )),
 ch("HARYANA", "Surajkund", "Haryana: Surajkund turns forty", "Act thirteen. Haryana.", "40TH", "Surajkund Crafts Festival", ["Art and culture", "Craftsmanship", "Twenty twenty-seven"], SRC + "Haryana Tourism", S(
  ("In Haryana, the Surajkund Crafts Festival turns forty.", "har", 3),
  ("Haryana Tourism announces the fortieth Surajkund International Atmanirbhar Crafts Festival, twenty twenty-seven.", FX(type="number", value=40, suffix="TH", label="Surajkund Crafts Festival", sub="Haryana Tourism")),
  ("It says the festival celebrates art, culture and craftsmanship that bring India together.", "har", 14),
  ("The official film shows performers and handmade crafts.", "har", 19),
 )),
 ch("KERALA", "Kerala", "Kerala: the festive lights", "Act fourteen. Kerala.", "KERALA", "Green Christmas", ["Festive season", "Varnotsavam", "Kerala Tourism"], SRC + "Kerala Tourism", S(
  ("We end in Kerala, where the festive season glows.", "ker", 2),
  ("Kerala Tourism's video is about taking the long way home, just to soak in the festive lights.", "ker", 6),
  ("It is tagged Green Christmas and Varnotsavam.", "ker", 11),
  ("Churches and streets light up after dark.", "ker", 15),
 )),
]

if __name__ == "__main__":
    d = feature(10, "india_tourism", "India Tourism: state by state", "VNN Special",
                "Thirteen places, thirteen official videos. In this VNN Special, a journey through India one state at a time, from Karnataka to Nagaland, told with videos from the tourism departments themselves.",
                CH, MEDIA, youtube={
                    'title': "India Tourism 2027: 13 Places Across India in Official Videos | VNN Special",
                    'hook': "INDIA, STATE BY STATE", 'hook2': '13 PLACES • OFFICIAL VIDEOS',
                    'first': "India tourism 2027: Shivagange and Honnavara in Karnataka, the Sundarbans, Longewala, Ladakh, Jharkhand, Bhojeshwar Temple, Rohtas, Devprayag, Statue of Unity, Khonoma, Mamallapuram, Surajkund and Kerala, shown in official state tourism videos.",
                    'tags': ['India tourism', 'India tourism 2027', 'Incredible India', 'Karnataka tourism', 'Sundarbans', 'Longewala', 'Ladakh tourism', 'Bhojeshwar Temple', 'Devprayag', 'Statue of Unity', 'Khonoma', 'Surajkund Mela', 'Kerala tourism'],
                    'hashtags': ['#IncredibleIndia', '#IndiaTourism', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Travel',
                    'trend_signal': "Vijay's order, 1 Jan 2027: a Special on India tourism from official state videos."})
    d["feature"].update(made="1 Jan 2027", facts_as_of="1 Jan 2027", look="special-v3")
    json.dump(d, open(__file__.replace("src_10_india_tourism.py", "10_india_tourism.json"), "w"), ensure_ascii=False, indent=1)
