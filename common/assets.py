#!/usr/bin/env python3
"""Download an official picture/video ONCE for both channels (VNN English + VNN Kannada).

  assets.py get <url> [--credit "PIB (X)"] [--account @PIB_India] [--key story-key] [--ledger-channel en]
      -> prints the local path. Same URL a second time = no download (cache hit).
  assets.py list            cache size and count

Cache folder: $VN_COMMON_CACHE (default ~/.vn_common_cache). Files are NOT committed to git (repo is already ~1 GB);
the tiny metadata line goes to common/assets/index.jsonl, and the story ledger gets the asset entry if --key is given.
Stdlib + curl-free (urllib). X videos: pass the direct mp4 from cdn.syndication.twimg.com (see english/CHANNEL_RULES.md 4a).
"""
import argparse, hashlib, json, os, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("VN_COMMON_CACHE") or os.path.expanduser("~/.vn_common_cache")
INDEX = os.path.join(HERE, "assets", "index.jsonl")


def _name(url):
    ext = os.path.splitext(url.split("?")[0])[1][:5] or ".bin"
    return hashlib.sha1(url.encode()).hexdigest()[:16] + ext


def get(url):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, _name(url))
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path, True
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 VNN-common"})
    with urllib.request.urlopen(req, timeout=60) as r, open(path + ".part", "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    os.replace(path + ".part", path)
    return path, False


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    g = s.add_parser("get"); g.add_argument("url")
    for x in ("credit", "account", "key"):
        g.add_argument("--" + x)
    g.add_argument("--ledger-channel", choices=("en", "kn"), default="en")
    s.add_parser("list")
    a = p.parse_args()
    if a.cmd == "list":
        files = os.listdir(CACHE) if os.path.isdir(CACHE) else []
        mb = sum(os.path.getsize(os.path.join(CACHE, f)) for f in files) / 1e6
        print(f"{len(files)} files, {mb:.0f} MB in {CACHE}")
        return
    path, hit = get(a.url)
    meta = {"url": a.url, "local": path, "credit": a.credit, "account": a.account}
    meta = {k: v for k, v in meta.items() if v}
    if not hit:
        os.makedirs(os.path.dirname(INDEX), exist_ok=True)
        with open(INDEX, "a", encoding="utf-8") as f:
            f.write(json.dumps(meta, ensure_ascii=False) + "\n")
    if a.key:
        subprocess.run([sys.executable, os.path.join(HERE, "ledger.py"), "put", a.key, "--channel", a.ledger_channel,
                        "--assets", json.dumps([meta])], check=True)
    print(("CACHE HIT " if hit else "DOWNLOADED ") + path)


if __name__ == "__main__":
    main()
