# common/ - one shared layer for VNN English and VNN Kannada

Rule: **research, find, download and render each thing once. The second channel reuses it and adds only what is language-specific** (script, voice, captions, its own uploads). Token policy: scripts first, AI only for judgment (`TOKEN_POLICY.md`).

This folder is **additive**: nothing in `english/` or `kannada/` is changed or moved, so the running bulletins, workflows and stream are untouched.

## The three-step habit (every task, either channel)
1. **Before researching a story:** `python3 common/ledger.py find <keywords>`. A match means facts, 2-source check, official pictures and the other channel's posting status already exist - use them, translate/rewrite only.
2. **After researching:** `python3 common/ledger.py put <key> --channel en|kn --research @r.json --assets @a.json` (key = `english-slug-YYYY-MM-DD`).
3. **Before posting / after posting:** `ledger.py status <key> --channel kn` shows what is done; `ledger.py put ... --output '{"youtube":"<link>"}'` records it. `ledger.py todo --channel kn` lists stories English posted that Kannada has not.

Downloads: `python3 common/assets.py get <url> --credit "PIB (X)" --key <story-key>` - the same URL is downloaded once for both channels (cache `~/.vn_common_cache`, not in git).

## What lives here
| Path | What | Shared by |
|---|---|---|
| `ledger.py`, `ledger/<key>.json` | one file per story: research (headline, facts, sources_checked, no_official), official assets (url, credit, account, start/dur), per-channel outputs (bulletin, youtube, short, fb, ig, x). One file per story = no git conflicts. Prune after 21 days. | both |
| `assets.py`, `assets/index.jsonl` | download-once cache of official photos/videos + metadata | both |
| `data/official_sources.json` | verified official X / Instagram accounts (national, international, Bengaluru) | both |
| `TOKEN_POLICY.md` | token rules (copy of project `token-policy.md`) | both |
| `SHARED_CODE.md` | which scripts are identical, which differ, and the order to merge them | both |

## What stays separate (never shared)
Language scripts and voices, channel logins and stream keys (`CHANNELS_MAP.md`), each channel's brand elements, rulebooks (`english/CHANNEL_RULES.md`, `kannada/CHANNEL_RULES.md`), render workflows and releases. Language-neutral research and pictures are shared; wording is not.

## Rules that keep it cheap
- A ledger entry never holds secrets, keys or logins.
- Facts in the ledger are in English. Kannada rewrites from them in its own words (no outlet names, same as English rules).
- A story older than 2 days is not reused as news (both rulebooks), but its assets remain reusable for 21 days.
- Whoever finds an official account or institution clip not listed in `data/` adds it there.
