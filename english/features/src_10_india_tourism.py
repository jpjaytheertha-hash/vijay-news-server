"""VNN Special 10 - India Tourism, state by state (Vijay, 1 Jan 2027 10:23: "one special around India tourism, considering all
that tourism videos I shared for all states ... go live today"; 10:25: "download all state wise tourism videos, check X handles").
Every clip is an OFFICIAL video from a state tourism department / ministry account on X (file video, credited to the owner).
Facts = the official post texts plus a few checked background facts (UNESCO Sundarbans 1987, Statue of Unity 182 m / 31 Oct 2018,
Sharavathi ~128 km / Jog Falls 253 m, Bhojeshwar lingam ~2.3 m / 11th century / ~28 km from Bhopal, Khonoma sanctuary 1998).
Facts as of 1 Jan 2027. Not used: Goa (festival posters), Telangana (year review montage), Tripura (ramp show), Maharashtra (tourist's
own captions), J&K Gulmarg (478 px), UP/Odisha/Assam/Himachal/Andhra (no recent official video found)."""
import json
from _lib import ch, feature, film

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
    "goa_t": m("tourismgoi_tambdi_surla_goa.mp4", "Ministry of Tourism"),
    "goa_m": m("tourismgoa_madani_festival.mp4", "Goa Tourism"),
    "mah_m": m("tourismgoi_menavali_ghat_maharashtra.mp4", "Ministry of Tourism"),
    "mah_n": m("mahatourism_naneghat_cave.mp4", "Maharashtra Tourism"),
    "him": m("tourismgoi_prashar_lake_himachal.mp4", "Ministry of Tourism"),
    "aru": m("tourismgoi_geker_sinying_arunachal.mp4", "Ministry of Tourism"),
    "lak": m("tourismgoi_minicoy_lakshadweep.mp4", "Ministry of Tourism"),
    "and": m("tourismgoi_sitapur_beach_andaman.mp4", "Ministry of Tourism"),
    "tri_c": m("tourismgoi_chabimura_tripura.mp4", "Ministry of Tourism"),
    "tri_r": m("tripuratourism_belonia_ramp_show.mp4", "Tripura Tourism"),
    "tel_p": m("tourismgoi_pandavula_gutta_telangana.mp4", "Ministry of Tourism"),
    "tel_r": m("traveltelangana_2026_review.mp4", "Telangana Tourism"),
    "jk": m("jandktourism_gulmarg_snow.mp4", "Directorate of Tourism Kashmir"),
    "meg": m("tourismgoi_wangala_meghalaya.mp4", "Ministry of Tourism"),
    "up": m("incredibleindia_dev_deepawali_varanasi.mp4", "Incredible India"),
    "kar_b": m("tourismgoi_badami_karnataka.mp4", "Ministry of Tourism"),
    "kar_s": m("tourismgoi_shivagange_karnataka.mp4", "Ministry of Tourism"),
    "raj_r": m("tourismgoi_rangji_temple_pushkar.mp4", "Ministry of Tourism"),
    "raj_h": m("tourismgoi_henna_sojat_rajasthan.mp4", "Ministry of Tourism"),
    "mp_k": m("tourismgoi_kahnakund_mp.mp4", "Ministry of Tourism"),
    "uk_k": m("tourismgoi_kaudiyala_uttarakhand.mp4", "Ministry of Tourism"),
    "uk_b": m("tourismgoi_berinag_uttarakhand.mp4", "Ministry of Tourism"),
    "lad_s": m("tourismgoi_suru_valley_ladakh.mp4", "Ministry of Tourism"),
    "lad_g": m("tourismgoi_gumbok_rangan_ladakh.mp4", "Ministry of Tourism"),
    "tn_p": m("tourismgoi_pichavaram_tamilnadu.mp4", "Ministry of Tourism"),
    "jh_m": m("tourismgoi_maluti_temples_jharkhand.mp4", "Ministry of Tourism"),
    "ker_t": m("tourismgoi_theyyam_kerala.mp4", "Ministry of Tourism"),
    "nag_h": m("tourismgoi_hornbill_nagaland.mp4", "Ministry of Tourism"),
    "guj_r": m("tourismgoi_rann_of_kutch_gujarat.mp4", "Ministry of Tourism"),
    "her": m("tourismgoi_heritage_recognition.mp4", "Ministry of Tourism"),
    "mus": m("tourismgoi_museums.mp4", "Ministry of Tourism"),
    "bie": m("tourismgoi_india_biennale.mp4", "Ministry of Tourism"),
    "ny": m("tourismgoi_new_year_2027_film.mp4", "Ministry of Tourism"),
    "odi": m("odishatourism_konark_festival_2026.mp4", "Odisha Tourism"),
    "as_s": m("aweassam_sielkal_peak.mp4", "Awesome Assam"),
    "as_m": m("aweassam_mahabhairav_tezpur.mp4", "Awesome Assam"),
    "as_g": m("aweassam_ganesh_devalaya_hajo.mp4", "Awesome Assam"),
    "del_r": m("delhitourism_red_fort_biennale.mp4", "Delhi Tourism"),
    "del_c": m("delhitourism_chandni_chowk_food.mp4", "Delhi Tourism"),
    "del_n": m("delhitourism_new_year_2027.mp4", "Delhi Tourism"),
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
  ("Every state and territory we could find, each in an official video, in one VNN Special.", FX(type="title", kicker="VNN Special", text="India • State by state • Official videos")),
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
  ("Next, Kerala, where the festive season glows.", "ker", 2),
  ("Kerala Tourism's video is about taking the long way home, just to soak in the festive lights.", "ker", 6),
  ("It is tagged Green Christmas and Varnotsavam.", "ker", 11),
  ("Churches and streets light up after dark.", "ker", 15),
 )),
ch('GOA', 'Goa', 'Goa: beyond the beaches', 'Act fifteen. Goa.', 'TAMBDI SURLA', 'Western Ghats', ['Beyond the beaches', 'Western Ghats', 'Madani Festival'], SRC + 'Ministry of Tourism ; Goa Tourism', S(
  ("Go beyond Goa's popular beaches, says the Ministry of Tourism.", 'goa_t', 1),
  ('Tambdi Surla is a lesser-known destination surrounded by the Western Ghats.', 'goa_t', 5),
  ("The ministry says it offers a glimpse into Goa's rich natural and cultural heritage.", 'goa_t', 10),
  ('Goa Tourism also announced the Madani Festival, on the second and third of January, twenty twenty-seven.', 'goa_m', 2),
  ('It promises live performances, food and a reason to come together.', 'goa_m', 14),
 )),
ch('MAHARASHTRA', 'Maharashtra', 'Maharashtra: Peshwa ghats and an ancient pass', 'Act sixteen. Maharashtra.', '18TH C.', 'Menavali Ghat', ['Krishna River', 'Peshwa-era legacy', 'Naneghat Cave'], SRC + 'Ministry of Tourism ; Maharashtra Tourism', S(
  ("On the banks of the Krishna River, Menavali Ghat holds a glimpse of Maharashtra's Peshwa-era legacy.", 'mah_m', 1),
  ('It was built in the eighteenth century and is associated with Nana Phadnavis.', 'mah_m', 4),
  ('The site has stone steps leading to the river, historic temples and a distinctive riverside setting.', 'mah_m', 7),
  ('Maharashtra Tourism also shows Naneghat Cave, a vital mountain pass and royal gallery.', 'mah_n', 8),
  ('It served the Satavahana dynasty more than two thousand years ago.', 'mah_n', 30),
 )),
ch('HIMACHAL', 'Himachal Pradesh', 'Himachal: Prashar Lake', 'Act seventeen. Himachal Pradesh.', 'PRASHAR', 'lake and floating island', ['Dhauladhar ranges', 'Floating island', 'Pagoda style temple'], SRC + 'Ministry of Tourism', S(
  ('In Himachal Pradesh, Prashar Lake sits in the Dhauladhar ranges.', 'him', 1),
  ('It is known for its scenic mountain setting.', 'him', 4),
  ('A floating island shifts position within the lake.', 'him', 7),
  ('Overlooking the water is the three storey Prashar Rishi Temple, in pagoda style and traditional Himachali architecture.', 'him', 10),
 )),
ch('ARUNACHAL PRADESH', 'Itanagar', 'Arunachal Pradesh: Geker Sinying', 'Act eighteen. Arunachal Pradesh.', 'GANGA LAKE', 'near Itanagar', ['Lush greenery', 'Native vegetation', 'Calm waters'], SRC + 'Ministry of Tourism', S(
  ('In Arunachal Pradesh, near Itanagar, is Geker Sinying, also called Ganga Lake.', 'aru', 1),
  ('It is surrounded by lush greenery, native vegetation and towering trees.', 'aru', 5),
  ("Its calm waters and forest setting offer a glimpse into the state's natural landscape.", 'aru', 9),
 )),
ch('LAKSHADWEEP', 'Minicoy', 'Lakshadweep: Minicoy island', 'Act nineteen. Lakshadweep.', 'MINICOY', 'southernmost island', ['Crescent shape', 'Lagoon', 'Lighthouse 1885'], SRC + 'Ministry of Tourism ; Incredible India', S(
  ('Minicoy is the southernmost island of Lakshadweep.', 'lak', 1),
  ('It is known for its crescent shape, lagoon and coconut groves.', 'lak', 4),
  ('Visitors can explore villages and visit the lighthouse, built in eighteen eighty-five.', 'lak', 7),
  ('They can also go kayaking, sailing and swimming.', 'lak', 10),
 )),
ch('ANDAMAN', 'Andaman', 'Andaman: Sitapur Beach, sunrise beach', 'Act twenty. Andaman.', 'SUNRISE', 'Sitapur Beach', ['Shaheed Dweep', 'Sunrise Beach', 'Bay of Bengal'], SRC + 'Ministry of Tourism', S(
  ('If Shaheed Dweep is on your Andaman itinerary, put Sitapur Beach on your list.', 'and', 2),
  ('It is popularly known as Sunrise Beach.', 'and', 8),
  ('It is famous for spectacular sunrise views.', 'and', 14),
  ('The first rays of the sun light up the Bay of Bengal in shades of gold.', 'and', 20),
 )),
ch('TRIPURA', 'Tripura', 'Tripura: Chabimura and the Unity Promo Fest', 'Act twenty-one. Tripura.', '34 KM', 'from Tripura Sundari Temple', ['Gomati River', 'Eco-tourism', 'Archaeology'], SRC + 'Ministry of Tourism ; Tripura Tourism', S(
  ('In Tripura, Chabimura is around thirty-four kilometres by road from the Tripura Sundari Temple.', 'tri_c', 1),
  ('The Ministry of Tourism calls it a major eco-tourism and archaeological destination.', 'tri_c', 4),
  ('It lies along the Gomati River.', 'tri_c', 7),
  ('Tripura Tourism also showed the Belonia Ramp Show at the Unity Promo Fest, twenty twenty-six.', 'tri_r', 3),
 )),
ch('TELANGANA', 'Telangana', 'Telangana: Pandavula Gutta and a year in review', 'Act twenty-two. Telangana.', 'KAKATIYA', 'Ramappa and beyond', ['Ramappa Temple', 'Pandavula Gutta', '2026 review'], SRC + 'Ministry of Tourism ; Telangana Tourism', S(
  ('In Telangana, Ramappa Temple shows the architectural brilliance of the Kakatiyas.', 'tel_p', 1),
  ("Pandavula Gutta, says the Ministry of Tourism, offers a glimpse into the region's much older past.", 'tel_p', 6),
  ('Telangana Tourism looked back on twenty twenty-six as a year of moments that made it special.', 'tel_r', 5),
  ('Its message: there is more to explore in twenty twenty-seven.', 'tel_r', 60),
 )),
ch('JAMMU AND KASHMIR', 'Gulmarg', 'Kashmir: Gulmarg under snow', 'Act twenty-three. Jammu and Kashmir.', 'GULMARG', 'Gulmarg Bowl', ['Thick snow', 'Kashmir tourism', 'Winter'], SRC + 'Directorate of Tourism Kashmir', S(
  ('In Kashmir, the tourism directorate shows the Gulmarg Bowl draped under thick snow.', 'jk', 1),
  ('The video is short and simple, and the snow says the rest.', 'jk', 10),
 )),
ch('MEGHALAYA', 'Meghalaya', 'Meghalaya: fifty years of Wangala', 'Act twenty-four. Meghalaya.', '50 YEARS', '100 Drums Wangala', ['Garo community', 'Harvest thanksgiving', 'Iconic festival'], SRC + 'Ministry of Tourism', S(
  ('In Meghalaya, the hundred drums Wangala Festival turns fifty.', 'meg', 2),
  ('The Ministry of Tourism calls it the iconic harvest thanksgiving festival of the Garo community.', 'meg', 8),
  ('The video shows the drums, the costumes and the celebration.', 'meg', 20),
 )),
ch('UTTAR PRADESH', 'Varanasi', 'Uttar Pradesh: Dev Deepawali in Varanasi', 'Act twenty-five. Uttar Pradesh.', 'DEV DEEPAWALI', 'Varanasi ghats', ['Countless diyas', 'Ghats glow', 'Incredible India'], SRC + 'Incredible India', S(
  ('Incredible India invited viewers to witness Varanasi in all its radiance.', 'up', 1),
  ('On Dev Deepawali, the ghats of Varanasi glow with countless diyas.', 'up', 8),
  ('The video shows lights, fireworks and crowds along the river.', 'up', 16),
 )),
ch('KARNATAKA', 'Karnataka', 'Karnataka again: Badami and Shivagange', 'Act twenty-six. Karnataka, again.', '6TH C.', 'Badami cave temples', ['Red sandstone cliffs', 'Chalukya dynasty', 'Shivagange shrines'], SRC + 'Ministry of Tourism', S(
  ('Karnataka again, this time with the Ministry of Tourism.', 'kar_b', 1),
  ('Badami is set against striking red sandstone cliffs.', 'kar_b', 4),
  ('It is known for sixth century rock-cut cave temples, showing the architectural brilliance of the Chalukya dynasty.', 'kar_b', 9),
  ('Near Bengaluru, Shivagange is a hill known for distinctive rock formations, temples and religious significance.', 'kar_s', 2),
  ('The hill holds several shrines and natural formations that made it an important pilgrimage site.', 'kar_s', 6),
 )),
ch('RAJASTHAN', 'Pushkar', 'Rajasthan again: Pushkar and Sojat', 'Act twenty-seven. Rajasthan, again.', 'HENNA', 'UNESCO heritage', ['Rangji Temple', 'South Indian and Rajput styles', 'Sojat henna'], SRC + 'Ministry of Tourism', S(
  ('Visiting Pushkar, the Ministry of Tourism says, means making time for Rangji Temple.', 'raj_r', 1),
  ('It stands apart for a distinctive blend of South Indian and Rajput architectural styles.', 'raj_r', 5),
  ('UNESCO has recognised henna, its rituals, aesthetics and social practices, as an Intangible Cultural Heritage of Humanity.', 'raj_h', 2),
  ('The Ministry of Tourism points to Sojat in Rajasthan.', 'raj_h', 8),
  ('The world is joining in celebrating an art India has lived for centuries.', 'raj_h', 12),
 )),
ch('MADHYA PRADESH', 'Kahnakund', 'Madhya Pradesh again: Kahnakund', 'Act twenty-eight. Madhya Pradesh, again.', 'KAHNAKUND', 'rock formations', ['Honeycomb patterns', 'Steep cliffs', 'Deep gorges'], SRC + 'Ministry of Tourism', S(
  ("At Kahnakund, nature's artistry is on display.", 'mp_k', 1),
  ('There are striking rock formations with honeycomb-like patterns.', 'mp_k', 5),
  ('The ministry also points to steep rocky cliffs and deep gorges.', 'mp_k', 10),
 )),
ch('UTTARAKHAND', 'Uttarakhand', 'Uttarakhand again: Kaudiyala and Berinag', 'Act twenty-nine. Uttarakhand, again.', '40 KM', 'from Rishikesh', ['Kaudiyala', 'Ganga riverbanks', 'Berinag, Kumaon'], SRC + 'Ministry of Tourism', S(
  ('Let the Ganga lead you a little further from Rishikesh.', 'uk_k', 1),
  ('Around forty kilometres away, Kaudiyala is where the river winds through forested hills.', 'uk_k', 5),
  ('It opens up to sandy riverbanks.', 'uk_k', 12),
  ('Berinag, in the Kumaon region, offers sweeping mountain views and a serene escape.', 'uk_b', 3),
 )),
ch('LADAKH', 'Ladakh', 'Ladakh again: Suru Valley and Gumbok Rangan', 'Act thirty. Ladakh, again.', 'SURU VALLEY', 'beyond Kargil', ['Green pastures', 'Wildflowers', 'Zanskar Valley'], SRC + 'Ministry of Tourism', S(
  ('Think you have seen all of Ladakh, the Ministry of Tourism asks, because there is another side.', 'lad_s', 1),
  ('Just beyond Kargil, Suru Valley has green pastures, colourful wildflowers, orchards and mountain villages.', 'lad_s', 5),
  ("It is a refreshing contrast to Ladakh's rugged terrain.", 'lad_s', 11),
  ('In the Zanskar Valley, Gumbok Rangan is called the revered Mountain of Gods.', 'lad_g', 2),
  ("It offers a spectacular glimpse of Ladakh's natural beauty.", 'lad_g', 7),
 )),
ch('TAMIL NADU', 'Pichavaram', 'Tamil Nadu again: Pichavaram mangroves', 'Act thirty-one. Tamil Nadu, again.', 'MANGROVES', 'near Chidambaram', ['Narrow canals', 'Kingfishers', 'Pelicans'], SRC + 'Ministry of Tourism', S(
  ('Just beyond Chidambaram lies Pichavaram.', 'tn_p', 1),
  ("The ministry calls it home to the world's second-largest mangrove forest.", 'tn_p', 4),
  ('Its backwaters weave through a maze of narrow canals, lined with dense mangroves.', 'tn_p', 7),
  ('Birdlife includes kingfishers and pelicans.', 'tn_p', 9),
 )),
ch('JHARKHAND', 'Maluti', 'Jharkhand again: the terracotta temples of Maluti', 'Act thirty-two. Jharkhand, again.', 'MALUTI', 'Dumka district', ['Terracotta temples', 'Baj Basanta dynasty', 'Carvings'], SRC + 'Ministry of Tourism', S(
  ('In Dumka district, Maluti is a village known for a remarkable cluster of terracotta temples.', 'jh_m', 1),
  ('They were built by the rulers of the Baj Basanta dynasty.', 'jh_m', 5),
  ('The intricate carvings depict scenes from mythology and everyday life.', 'jh_m', 9),
 )),
ch('KERALA', 'Kerala', 'Kerala again: Theyyam', 'Act thirty-three. Kerala, again.', 'THEYYAM', 'North Kerala', ['Drums', 'Traditional costumes', 'Face art'], SRC + 'Ministry of Tourism', S(
  ('With the beat of drums, Theyyam brings the ritual traditions of North Kerala to life.', 'ker_t', 1),
  ('The performers wear traditional costumes and face art.', 'ker_t', 6),
  ('The Ministry of Tourism invites you to witness Theyyam on a visit to Kerala.', 'ker_t', 12),
 )),
ch('NAGALAND', 'Nagaland', 'Nagaland again: the Hornbill Festival', 'Act thirty-four. Nagaland, again.', 'HORNBILL', 'Festival of Nagaland', ['Tribes together', 'Dance and music', 'Crafts and cuisine'], SRC + 'Ministry of Tourism', S(
  ('Experience the vibrant spirit of Nagaland at the Hornbill Festival.', 'nag_h', 2),
  ("It is a celebration of the state's rich cultural heritage.", 'nag_h', 8),
  ("It brings together the state's tribes through dance, music, crafts and cuisine.", 'nag_h', 14),
 )),
ch('GUJARAT', 'Dhordo', 'Gujarat again: the Rann of Kutch', 'Act thirty-five. Gujarat, again.', 'WHITE DESERT', 'Dhordo, Kutch', ['1 Nov 2026 to 7 Mar 2027', 'Folk music', 'Handicrafts'], SRC + 'Ministry of Tourism', S(
  ('Ready for the magic of the Rann of Kutch?', 'guj_r', 2),
  ('From the first of November twenty twenty-six to the seventh of March twenty twenty-seven, Dhordo in Kutch comes alive.', 'guj_r', 8),
  ('There is folk music, traditional dance and handicrafts.', 'guj_r', 22),
  ('And there is the breathtaking beauty of the White Desert.', 'guj_r', 40),
 )),
ch('ODISHA', 'Konark', 'Odisha: the Konark Festival', 'Act thirty-six. Odisha.', '37TH', 'Konark Festival', ['Sun Temple backdrop', 'Four days of performances', 'Art and heritage'], SRC + 'Odisha Tourism', S(
  ('In Odisha, the thirty-seventh Konark Festival unfolded in twenty twenty-six.', 'odi', 2),
  ('Odisha Tourism describes an evening of artistic brilliance and captivating performances.', 'odi', 14),
  ('The backdrop is the magnificent Sun Temple.', 'odi', 30),
  ('Four days of endless expressions of art and heritage.', 'odi', 50),
 )),
ch('ASSAM', 'Assam', 'Assam: peaks, temples and Ahom architecture', 'Act thirty-seven. Assam.', '1744', 'Ganesh Devalaya, Hajo', ['Sielkal Peak', 'Mahabhairav Mandir', 'Ahom era'], SRC + 'Awesome Assam', S(
  ('Awesome Assam shares a magical view from Sielkal Peak, near Tumjang, in Dima Hasao.', 'as_s', 1),
  ('It is one of the highest peaks in Assam.', 'as_s', 12),
  ('In Tezpur, it points to Mahabhairav Mandir, a shrine to Lord Shiva in his fierce Bhairava form.', 'as_m', 3),
  ('The Ganesh Devalaya in Hajo was built in seventeen forty-four, in the reign of Ahom King Pramatta Singha.', 'as_g', 2),
  ('It stands very near the famous Hayagriv Madhav Temple.', 'as_g', 25),
 )),
ch('DELHI', 'Delhi', 'Delhi: Red Fort, food lanes and a bucket list', 'Act thirty-eight. Delhi.', 'RED FORT', 'India Biennale', ['Dekho Meri Dilli', 'Chandni Chowk', '2027 bucket list'], SRC + 'Delhi Tourism', S(
  ('Delhi Tourism shows how art and imagination turn the historic Red Fort into a canvas.', 'del_r', 2),
  ('That was the India Biennale twenty twenty-six.', 'del_r', 15),
  ('Then follow your taste buds through the lanes of Chandni Chowk.', 'del_c', 3),
  ('Sizzling parathas, tangy chaat and chole bhature are on the menu.', 'del_c', 20),
  ('And Delhi Tourism wishes everyone a very Happy New Year, with a twenty twenty-seven Delhi bucket list.', 'del_n', 2),
 )),
ch('HERITAGE', 'India', "India's heritage, recognised", "Act thirty-nine. India's heritage.", '103', 'Ramsar sites', ['Over 60 cheetahs', '45 World Heritage Sites', '17 cultural elements'], SRC + 'Ministry of Tourism', S(
  ("India's natural and cultural heritage continues to gain global recognition, says the Ministry of Tourism.", 'her', 2),
  ('As highlighted by the Prime Minister in Mann Ki Baat, India now has one hundred and three Ramsar sites.', 'her', 10),
  ('It has over sixty cheetahs and forty-five UNESCO World Heritage Sites.', 'her', 20),
  ('It also has seventeen elements on the Intangible Cultural Heritage List.', 'her', 30),
  ('Museums tell the same story: from the Bihar Museum in Patna to the Vadnagar Archaeological Museum in Gujarat.', 'mus', 10),
  ('And the India Biennale brings one hundred and eight days of art, architecture and design to Delhi this December.', 'bie', 10),
 )),
ch('NEW YEAR', 'India', 'A new year, new journeys', 'Act forty. A new year.', '2027', 'Happy New Year', ['New journeys', 'Fresh perspectives', 'Places that surprise you'], SRC + 'Ministry of Tourism', S(
  ('We end as the Ministry of Tourism began the year.', 'ny', 2),
  ('A new year brings new journeys, fresh perspectives and countless stories waiting to unfold.', 'ny', 8),
  ("Here's to a year of discovering places that surprise you.", 'ny', 20),
  ('And experiences that stay with you.', 'ny', 30),
  ('Happy New Year, twenty twenty-seven.', 'ny', 38),
 )),
]


# Vijay, 1 Jan 2027 11:40: every chapter opens with the ORIGINAL official video played full screen (own sound, audio "replace" = keep
# only speech, rest our bed) for FILM_SECS, then the narration starts. The narrated shots of the same clip continue after that point.
import subprocess as _sp, os as _os
FILM_SECS = 8
_MD = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "common", "media", "2026-12-31")
def _clip_len(key):
    f = MEDIA[key]["image"].rsplit("/", 1)[-1]
    try: return float(_sp.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", _os.path.join(_MD, f)]).decode().strip())
    except Exception: return 0.0
def _expand(chs):
    out = []
    for c in chs:
        key = next((sp[0] for _, sp in c["sentences"] if isinstance(sp, tuple)), None)
        L = _clip_len(key) if key else 0
        if key and L >= 5:
            d = min(FILM_SECS, int(L) - 1)
            owner = MEDIA[key]["credit"].split(" (X)")[0]
            out.append(film(c["place"], c["place"] + ": the official video", "", key, 0, d,
                            "This official video from " + owner + " shows " + c["place"] + ".", c["sources"], tag="OFFICIAL FILM",
                            facts=["Original official video", "Shown with its original sound", "Source credited on screen"]))
            if L > d + 4:   # narrated shots of the same clip continue where the film stopped
                c["sentences"] = [(t, (sp[0], (sp[1] if sp[1] >= d else sp[1] + d) if sp[1] + d < L - 1 or sp[1] >= d else sp[1])) if isinstance(sp, tuple) and sp[0] == key else (t, sp) for t, sp in c["sentences"]]
        out.append(c)
    return out
CH = _expand(CH)

if __name__ == "__main__":
    d = feature(10, "india_tourism", "India Tourism: state by state", "VNN Special",
                "A journey through India, one state at a time, told with official videos from the tourism departments and the Ministry of Tourism themselves.",
                CH, MEDIA, youtube={
                    'title': "India Tourism 2027: Every State in Official Videos | VNN Special",
                    'hook': "INDIA, STATE BY STATE", 'hook2': 'EVERY STATE • OFFICIAL VIDEOS',
                    'first': "India tourism 2027: Shivagange and Honnavara in Karnataka, the Sundarbans, Longewala, Ladakh, Jharkhand, Bhojeshwar Temple, Rohtas, Devprayag, Statue of Unity, Khonoma, Mamallapuram, Surajkund and Kerala, shown in official state tourism videos.",
                    'tags': ['India tourism', 'India tourism 2027', 'Incredible India', 'Karnataka tourism', 'Sundarbans', 'Longewala', 'Ladakh tourism', 'Bhojeshwar Temple', 'Devprayag', 'Statue of Unity', 'Khonoma', 'Surajkund Mela', 'Kerala tourism'],
                    'hashtags': ['#IncredibleIndia', '#IndiaTourism', '#VNNSpecial'],
                    'playlist': 'VNN Specials', 'playlist2': 'Travel',
                    'trend_signal': "Vijay's order, 1 Jan 2027: a Special on India tourism from official state videos."})
    for _s in d["stories"]:
        if _s.get("film"): _s["film"]["audio"] = "replace"
    d["feature"].update(made="1 Jan 2027", facts_as_of="1 Jan 2027", look="special-v3")
    json.dump(d, open(__file__.replace("src_10_india_tourism.py", "10_india_tourism.json"), "w"), ensure_ascii=False, indent=1)
