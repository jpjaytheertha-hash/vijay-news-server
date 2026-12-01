"""Lok Sabha vote → BREAKING story 1 for VNN English (Vijay, 1 Dec 2026 18:41 / 18:45 / 18:52 "check how Kannada channel
has set up. Do the same" – mirrors kannada/breaking_vote.py, commits 4bfa1e5 + c445327).
python3 breaking_vote_en.py <ayes> <noes> <abstain or -1 if not declared> <awaited|passed|defeated>
Numbers ONLY as declared by the Chair (Sansad TV display / Lok Sabha Secretariat / PIB), checked in 2 sources.
Sets story["breaking_votes"] → make_bulletin.py draws the big vote panel for the whole story and the floating 3D
BREAKING NEWS title over today's Sansad TV voting video (full screen)."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ayes, noes, ab, status = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
need = -(-2 * (ayes + noes) // 3)
VOTE = "https://video.twimg.com/amplify_video/2127746822852759553/vid/avc1/1920x1080/eJ8kAZo6arsISwj9.mp4"   # Sansad TV, 1 Dec voting
SHAH = "https://video.twimg.com/amplify_video/2127679218935070721/vid/avc1/1920x1080/5WYJlKwKSsdY_cbi.mp4"   # Sansad TV, Amit Shah in the House

def words(n):
    o = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    t = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
    if n < 20: return o[n]
    if n < 100: return t[n // 10] + ("-" + o[n % 10] if n % 10 else "")
    return o[n // 100] + " hundred" + (" and " + words(n % 100) if n % 100 else "")

p = os.path.join(HERE, "bulletin.json"); d = json.load(open(p)); s = d["stories"][0]
nums = (f"{words(ayes).capitalize()} members voted in favour and {words(noes)} against" + (f", with {words(ab)} abstaining. " if ab >= 0 else ". ") +
        f"A two-thirds majority of those present and voting, {words(need)}, was needed. ")
if status == "awaited":
    s["headline"] = f"Women's quota bill clears first Lok Sabha vote, {ayes} to {noes}"
    s["headline_spoken"] = "The constitution amendment on women's reservation and delimitation has cleared its first vote in the Lok Sabha."
    first = "The constitution amendment linking women's reservation to a redrawing of constituencies has cleared its first vote in the Lok Sabha. "
    tail = "Counting of the paper slips is still on, and the Speaker will announce the final result. "
    st = "FIRST DIVISION • FINAL COUNT AWAITED"
elif status == "passed":
    s["headline"] = f"Lok Sabha passes women's quota amendment, {ayes} to {noes}"
    s["headline_spoken"] = "The Lok Sabha has passed the constitution amendment on women's reservation and delimitation."
    first = "The Lok Sabha has passed the constitution amendment linking women's reservation to a redrawing of constituencies. "
    tail = "The bill now goes to the Rajya Sabha. "
    st = "BILL PASSED • NEXT: RAJYA SABHA"
else:
    s["headline"] = f"Women's quota amendment falls short in Lok Sabha, {ayes} to {noes}"
    s["headline_spoken"] = "The constitution amendment on women's reservation and delimitation has failed to get a two-thirds majority in the Lok Sabha."
    first = "The constitution amendment linking women's reservation to a redrawing of constituencies has failed in the Lok Sabha. "
    tail = ""
    st = "BILL FAILS TWO-THIRDS TEST"
rest = ("Home Minister Amit Shah told the House that no seat reserved for Scheduled Castes or Scheduled Tribes will be reduced. "
        "Congress leader Gaurav Gogoi questioned redrawing seats before the census is complete. "
        "In April, an earlier version of the amendment had failed, with two hundred and ninety-eight votes for and two hundred and thirty against.")
s["body"] = first + nums + tail + rest
s["breaking_votes"] = {"for": ayes, "against": noes, "need": need, "status": st}
if ab >= 0: s["breaking_votes"]["abstain"] = ab
s["stat"], s["stat_label"] = f"{ayes}–{noes}", "Ayes – Noes"
s["facts"] = [f"Ayes {ayes} • Noes {noes}" + (f" • Abstain {ab}" if ab >= 0 else ""), f"Two-thirds needed: {need}", st.title()]
s["tag"], s["section"] = "BREAKING", "Breaking News"
s.pop("no_official", None)
s["shots"] = [
    {"line": " ".join(first.split()[:5]), "image": VOTE, "credit": "Sansad TV (X)", "textimg": True, "start": 2},
    {"line": " ".join(nums.split()[:5]), "image": VOTE, "credit": "Sansad TV (X)", "textimg": True, "start": 40},
    {"line": "Home Minister Amit Shah told", "image": SHAH, "credit": "Sansad TV (X)", "textimg": True, "start": 5},
    {"line": "Congress leader Gaurav Gogoi questioned", "image": "https://pbs.twimg.com/media/HYWYz9naoAAooTM?format=jpg&name=large",
     "credit": "Sansad TV (X) • File photo"},
    {"line": "In April, an earlier version", "image": VOTE, "credit": "Sansad TV (X)", "textimg": True, "start": 120},
]
if tail: s["shots"].insert(2, {"line": " ".join(tail.split()[:5]), "image": VOTE, "credit": "Sansad TV (X)", "textimg": True, "start": 80})
for x in s["shots"]: assert x["line"] in s["body"], x["line"]
src = " ; 1 Dec first division 316–148–1: Deccan Chronicle live 18:30, The Hans India, Samyukta Karnataka ; final 363–166 (529 voted): Deccan Chronicle, Outlook, The News Minute ; Sansad TV (X) 2127746936841384406 (voting), 2127681771391398114 + 2127687701109617044 (Amit Shah)"
if src not in s.get("sources_checked", ""): s["sources_checked"] = s.get("sources_checked", "") + src
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("story 1:", s["headline"]); print(s["body"]); print(s["breaking_votes"])
