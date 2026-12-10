# VNN COMMON REPOSITORY (Kannada + English) – read this before any new work

One shared place so the two channels never repeat research, pictures, videos or posts.
Lives in this repo (`common/`). Both channels' chats and scheduled tasks use the same files.

## 3 steps, every time (costs no AI tokens)
1. **Find:** `python3 common/registry.py find <keyword>` – is the topic/picture/video already done?
2. **Claim:** `python3 common/registry.py claim <topic-id> <en|kn> <job>` – refused with "ALREADY …" if someone has it; then REUSE the listed file.
3. **Done:** `python3 common/registry.py done <topic-id> <en|kn> <job> <path-or-url>`; add every new picture/video with `asset`.

## What is shared and what is not
| Shared (do once, both use) | Per channel (never shared) |
|---|---|
| Research + verified facts + sources (`common/research/<topic-id>.md`, language-neutral, English notes) | Script, voice, thumbnail text, title, captions (Kannada vs English) |
| Pictures, official clips, maps, number cards without text (`common/media/`, index in registry `assets`) | Account, stream key, posting handles, voice key |
| Special/explainer topic list: the English Special is built first, Kannada translates it (standing rule 9 Dec) | Channel-specific rules (`english/CHANNEL_RULES.md`, `kannada/CHANNEL_RULES.md`) |
| Posted log `common/social/posted.csv` (date, channel, platform, topic-id, url) so the same story is not posted twice in a day on a platform | Daily caps per channel (posting-variety-rule) |
| Live-stream bulletin story pool: one topic list, each channel picks its own order | Live stream encoder/server |

## Job names (use exactly)
`research` and `media` are ONE job for both channels (first to claim owns it; the other reuses). `special`, `reel`, `short`, `post`, `live` are per channel.

## Rules
- Text on pictures/cards: make the shared asset TEXT-FREE (or save the blank + the per-language version separately), so both can use it.
- Every asset records its source and licence (original/own, official PIB/MoD, Pixabay, etc.) – never an unlicensed photo.
- Facts older than 48 h: re-check before reuse; note `facts_as_of` in the research file.
- One topic id = `YYYY-MM-DD-short-english-slug`. Never create a second id for the same story: `find` first.
- Secrets are never written here.
- Conflicts: git pull before writing; registry.json is small, edit only through registry.py.
