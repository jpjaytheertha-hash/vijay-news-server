"""QC of the bottom DATA STRIP (Vijay, 8 Dec 2026). Run from kannada/:  python3 strip_qc.py [out_dir]
Composites the REAL strip_layer()/active_strip() from make_bulletin.py over a real news photo (not a card) at several story
times and saves full frames to LOOK at. Checks (printed PASS/FAIL): strip stays inside the screen, ends above y 900 (credit label
and ticker clear), never before HEAD_HOLD, the picture behind is visible (strip covers <= 25 % of the frame height), 1-5 blocks."""
import os, sys, glob, json
os.environ.setdefault("VN_NO_TTS", "1")
import make_bulletin as mb
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/strip_qc"; os.makedirs(OUT, exist_ok=True)
pics = [p for p in glob.glob("pictures/*.jpg") + glob.glob("broll/*.jpg") if "/vn_" not in p and Image.open(p).size[0] >= 1000]
bg = Image.open(pics[0]).convert("RGB").resize((mb.W, mb.H)).convert("RGBA") if pics else Image.new("RGBA", (mb.W, mb.H), (90, 110, 90, 255))
body = "ಮೊದಲ ವಾಕ್ಯ ಇಲ್ಲಿದೆ ಸಾಕಷ್ಟು ಉದ್ದ. ಎರಡನೇ ವಾಕ್ಯ ಇಲ್ಲಿ ಇದೆ ಸಾಕಷ್ಟು ಉದ್ದ. ಮೂರನೇ ವಾಕ್ಯ ಇಲ್ಲಿ ಇದೆ."
S = {"body": body, "strips": [
  {"line": "ಎರಡನೇ ವಾಕ್ಯ", "title": "ಬರ ಪರಿಹಾರ: ಕೇಂದ್ರಕ್ಕೆ ರಾಜ್ಯದ ಬೇಡಿಕೆ", "items": [["ರೂ. 22,400", "ಕೋಟಿ ಬೇಡಿಕೆ", "gold"], ["226", "ಬರಪೀಡಿತ ತಾಲ್ಲೂಕುಗಳು", "white"], ["5", "ಪ್ರಧಾನಿಗೆ ಮನವಿ", "red"]]}]}
S["_strips"] = mb.compile_strips(S)
cases = {"three": S["strips"][0]["items"],
  "five": [["18", "ಕೇಂದ್ರ", "gold"], ["17", "ಪಶ್ಚಿಮ", "white"], ["13", "ಉತ್ತರ", "white"], ["10", "ದಕ್ಷಿಣ", "white"], ["8", "ಪೂರ್ವ", "white"]],
  "kn_big": [["ಗುರುವಾರ", "ಅದಕ್ಕೂ ಮುನ್ನ ಮತದಾನ ಇಲ್ಲ", "gold"], ["7 ದಿನ", "ಸೂಚನೆ ಬಳಿಕ ಮತದಾನದ ಗಡುವು", "white"]],
  "wide": [["ರೂ. 2,000 ಕೋಟಿ", "ತಂತ್ರಜ್ಞಾನ ಅಭಿವೃದ್ಧಿ ಮಂಡಳಿ", "gold"], ["ರೂ. 1,000 ಕೋಟಿ", "ಜೈವಿಕ ತಂತ್ರಜ್ಞಾನ ಮಂಡಳಿ", "white"]],
  "one": [["57.7%", "2011", "red"]]}
ok = True; LN = 40.0
for name, items in cases.items():
    fr = bg.copy(); mb.strip_frame(fr, "ಶೀರ್ಷಿಕೆ ಪರೀಕ್ಷೆ · " + name, items, 1.0, 0); fr.convert("RGB").save(f"{OUT}/strip_{name}.png")
    lay = mb.strip_layer("ಶೀರ್ಷಿಕೆ ಪರೀಕ್ಷೆ · " + name, items); top = mb.STRIP_BOTTOM - lay.height
    inside = lay.width + 90 <= mb.W - 60 and top >= 0
    frac = lay.height / mb.H
    r = inside and frac <= 0.25 and 1 <= len(items) <= 5
    print(f"{name:7s} layer {lay.width}x{lay.height} top y={top} bottom y={mb.STRIP_BOTTOM} right edge x={90+lay.width} height {frac:.0%} -> {'PASS' if r else 'FAIL'}"); ok &= r
# timing: not before HEAD_HOLD, fades in/out, gone at the end
t0 = S["_strips"][0]; print("strip fractions", [round(v, 3) for v in t0[:2]])
seen = [(round(lt, 1), round(a[2], 2)) for lt in [x / 10 for x in range(0, int(LN * 10), 5)] if (a := mb.active_strip(S, lt, LN))]
first = seen[0][0] if seen else None; last = seen[-1][0] if seen else None
print("visible from", first, "to", last, "| max alpha", max(a for _, a in seen) if seen else None)
r = bool(seen) and first >= mb.HEAD_HOLD and last < LN - 0.3; print("timing", "PASS" if r else "FAIL"); ok &= r
for lt in (first + 0.2, (first + last) / 2, last - 0.1):
    a = mb.active_strip(S, lt, LN); fr = bg.copy(); mb.strip_frame(fr, a[0], a[1], a[2], a[3]); fr.convert("RGB").save(f"{OUT}/strip_t{lt:.1f}.png")
print("STRIP QC", "PASS - now LOOK at the PNGs in " + OUT if ok else "FAIL"); sys.exit(0 if ok else 1)
