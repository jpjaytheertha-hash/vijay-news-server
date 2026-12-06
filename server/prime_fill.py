#!/usr/bin/env python3
"""VNN Special prime-time slot (Vijay, 6 Dec 2026: "like on the kannada channel there is a dedicated 8PM slot, please do
that way here also"; he chose "8 PM + repeats"). stream.sh calls this when the playlist is rebuilt shortly before 8 PM:
it picks what to play from now until 8 PM so the new Special starts on time.

  prime_fill.py <gap_seconds> <news_slot_seconds> <max_news_slots> <specials: name=sec,…> <promos: name=sec,…>
prints the chosen items, one per line: "NEWS", "SPECIAL <name>" or "PROMO <name>" (in play order), then "LEFT <s>".
Order: news slots first, then at most one older Special, then short promos to fill the rest (each promo at most twice
in a row of fillers, at most 8 fillers). The leftover (premiere starts that many seconds early/late) is minimised."""
import itertools, sys


def parse(s):
    out = []
    for part in filter(None, s.split(",")):
        n, _, v = part.rpartition("=")
        try: out.append((n, int(float(v))))
        except ValueError: pass
    return [x for x in out if x[1] > 0]


LATE = 90       # the premiere may start up to 90 s after 8 PM …
FILLER = 40     # … and every filler promo costs as much as 40 s of timing error (a wall of promos looks bad)


def fill(R, promos, max_items=4, max_rep=2):
    """multiset of promos (≤ max_items) whose total is closest to R, at most LATE seconds over."""
    best = (abs(R), R, ())
    pool = [p for p in promos for _ in range(3 if p[1] <= 15 else 1)]   # a long promo once; the 8-s teaser up to 3 times
    seen = set()
    for k in range(1, min(max_items, len(pool)) + 1):
        for combo in itertools.combinations(range(len(pool)), k):
            items = tuple(sorted(pool[i] for i in combo))
            if items in seen: continue
            seen.add(items)
            tot = sum(v for _, v in items)
            if tot - R > LATE: continue
            sc = abs(R - tot) + FILLER * k
            if sc < best[0]: best = (sc, R - tot, items)
    return best


def main():
    gap, slot, maxn = int(float(sys.argv[1])), int(float(sys.argv[2])), int(sys.argv[3])
    specials, promos = parse(sys.argv[4] if len(sys.argv) > 4 else ""), parse(sys.argv[5] if len(sys.argv) > 5 else "")
    promos = promos[:6]
    best = None
    for n in range(0, maxn + 1):
        if slot <= 0 and n: break
        for sp in [None] + specials:
            used = n * slot + (sp[1] if sp else 0)
            if used - gap > LATE: continue
            sc, left, items = fill(gap - used, promos)
            score = (sc, -n)   # smallest timing error (fillers counted), then more news
            if best is None or score < best[0]: best = (score, n, sp, items, left)
    if best is None:
        print("LEFT", gap); return
    _, n, sp, items, left = best
    for _ in range(n): print("NEWS")
    if sp: print("SPECIAL", sp[0])
    for name, _ in items: print("PROMO", name)
    print("LEFT", left)


if __name__ == "__main__":
    main()
