"""Vertical reel built from a story's OWN pictures (official photos/video, else stock/Commons/AI picture) – never plain colour.
Vijay, 9 Dec 2026 07:45/09:28: replacement for plain-blue reels. Full-bleed 1080x1920, slow zoom, VNN template (logo, chip, headline, footer,
AI tag) from vertical.py, 3 caption lines, picture credit, brand bed (or the video's own sound).
  python3 reel_pics.py STORY.json OUT.mp4 --pic A.jpg --pic B.jpg [--video V.mp4] [--credit "Photo: X"] [--secs 24] [--focus 0.5]
STORY.json = one story object of bulletin.json. Gate afterwards: python3 reelcut.py audit OUT.mp4"""
import argparse, json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vertical as V

def run(c): subprocess.run(c, check=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("story"); ap.add_argument("out")
    ap.add_argument("--pic", action="append", default=[]); ap.add_argument("--video"); ap.add_argument("--credit", default="")
    ap.add_argument("--secs", type=float, default=24); ap.add_argument("--focus", type=float, default=0.5); ap.add_argument("--vstart", type=float, default=0); ap.add_argument("--no-ai", action="store_true")
    a = ap.parse_args(); s = json.load(open(a.story))
    V.NO_AI = a.no_ai
    V.WIN_Y, V.WIN_H, V.CRED_Y, V.CAP_Y, V.FOOT_Y = V.LAYOUTS["story"]
    td = tempfile.mkdtemp(prefix="reelp_"); T = a.secs
    chip = V.SECTION.get(str(s.get("tag", "")).upper(), str(s.get("tag", "")).upper())
    tm = os.path.join(td, "tmpl.png"); V.template(s["headline"], chip, s.get("place", ""), tm)
    lines = V.caption_lines(s.get("body", ""), None, 0, T)[:4]
    caps = []
    for i, (st, en, txt) in enumerate(lines):
        p = os.path.join(td, f"cap{i}.png"); V.text_png(txt, p, "cap"); caps.append((st, min(en, T), p))
    cred = None
    if a.credit:
        cred = os.path.join(td, "cred.png"); V.text_png(a.credit, cred, "cred")
    W, H = V.W, V.H; segs = []
    n = max(1, len(a.pic)) if not a.video else 1
    for i in range(n):
        o = os.path.join(td, f"seg{i}.mp4"); d = T / n
        if a.video:
            vf = f"scale=-2:{H}:flags=lanczos,crop={W}:{H}:(iw-{W})*{a.focus}:0,setsar=1,format=yuv420p"
            run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.vstart), "-i", a.video, "-t", f"{d:.2f}", "-vf", vf, "-r", "30", "-an", "-c:v", "libx264", "-crf", "20", o])
        else:
            z = f"scale=-2:{int(H*1.18)}:flags=lanczos,crop={int(W*1.18)}:{int(H*1.18)}:(iw-{int(W*1.18)})*{a.focus}:0,zoompan=z='1.0+0.10*on/{int(d*30)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,format=yuv420p"
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", f"{d:.2f}", "-i", a.pic[i], "-vf", z, "-an", "-c:v", "libx264", "-crf", "20", o])
        segs.append(o)
    lst = os.path.join(td, "l.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in segs))
    pic = os.path.join(td, "pic.mp4"); run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", pic])
    ins = ["-i", pic, "-i", tm] + sum([["-i", c[2]] for c in caps], []) + (["-i", cred] if cred else [])
    fc = "[0:v][1:v]overlay=0:0[v0]"; last = "v0"; k = 2
    for j, (st, en, _) in enumerate(caps):
        fc += f";[{last}][{k}:v]overlay=0:0:enable='between(t,{st:.2f},{en:.2f})'[v{j+1}]"; last = f"v{j+1}"; k += 1
    if cred: fc += f";[{last}][{k}:v]overlay=0:0[vc]"; last = "vc"; k += 1
    use_src = bool(a.video) and subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", a.video], capture_output=True, text=True).stdout.strip()
    if use_src: ain = ["-ss", str(a.vstart), "-t", f"{T}", "-i", a.video]; af = f"[{k}:a]afade=t=out:st={T-1:.1f}:d=1,volume=1.0[a]"
    else: ain = ["-stream_loop", "-1", "-i", os.path.join(HERE, "audio2", "bed.wav")]; af = f"[{k}:a]atrim=0:{T},afade=t=in:d=0.8,afade=t=out:st={T-1.5:.1f}:d=1.5,volume=0.55[a]"
    run(["ffmpeg", "-v", "error", "-y"] + ins + ain + ["-filter_complex", fc + ";" + af, "-map", f"[{last}]", "-map", "[a]", "-t", f"{T}", "-r", "30",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", a.out])
    print("OK", a.out)

if __name__ == "__main__": main()
