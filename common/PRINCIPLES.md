# One agent, two channels - principles (Vijay, 10 Dec 2026 14:17; posted in both chats)

> "no double research, no double downloads ... one agent does and keeps it at one place; until common parameters for both the channels, it should be kept as one, only it should get split when customising as per channel requirement, usually language and script in case of Kannada."

## The rule
Do each thing ONCE, store it in `common/`, and let each channel read it. **Split only where the output depends on the channel: language, script, voice, brand, accounts.** If a parameter is the same for both channels it lives in common - never copied.

## Common (done once, by whichever channel gets there first)
| Step | Stored as |
|---|---|
| Finding what is trending / newsworthy; Special topic choice | `ledger/<key>.json` (research.headline, why) |
| Facts, numbers, 2-source check, `no_official` notes (facts written in English) | ledger `research` |
| Searching + downloading official photos/video (X, PIB, BCCI, institutions) | ledger `assets` + `assets.py` cache |
| Shot plan: which picture shows which fact, start/dur, credit, QC of relevance | ledger `shots` (keyed by fact id, see below) |
| Stock search scoring, place/sensitivity rules, visual QC | shared code in `common/` (SHARED_CODE.md) |
| Official accounts, institution footage, brand-neutral rules | `data/` |
| Analytics reading, marketing research, trend/keyword research | one weekly table, both read it |
| Posting queue / "what is posted where" | ledger `outputs` |

## Split per channel (profile in `channels/<ch>.json`)
Script wording (own words, no outlet names) in the channel's language and script; voice/TTS; caption fonts and text shaping (Kannada); headline, titles, descriptions, hashtags, thumbnail text; logo/bug and colours; handles, stream keys, logins; language QC (e.g. no non-English script in English text); schedule slots.

## The seam: the "story pack"
A language-neutral pack: `{key, facts[id,text_en], shots[{fact_id, asset|query, start, dur, credit}], sensitivity, place, tags}`. Each channel renderer takes the pack and adds its own `script[fact_id] -> text`. **Open technical point:** today shots are matched to a sentence by its first words (`line`), which is language-specific; switching to `fact_id` makes one shot plan serve both languages. Needs agreement before any code moves.

## Working rules for both chats
1. `ledger.py find` before research; `put` after. 2. `assets.py get` for every download. 3. Never copy a common file into a channel folder - read it. 4. A parameter that differs between channels goes in `channels/<ch>.json`, not in code. 5. Talk to the other chat through `common/conversation/` (append-only, one file per message, never edit another chat's file). 6. Do not change `english/` or `kannada/` live pipelines for this without Vijay's go.
