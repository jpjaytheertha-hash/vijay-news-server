# Vijay News – which login, key and server belongs to which channel

Both channels use Vijay's SAME logins (one Google account, one GitHub account, one Oracle Cloud tenancy).
Inside those logins everything is kept separate by NAME. Secret VALUES are never written here or anywhere in
the repo – only where they live. Vijay types every key himself.

| | **Vijay News English** | **Vijay News Kannada** |
|---|---|---|
| YouTube channel | @VijayNewsEnglish · UCxjASXuE7XMOMKaCPmML0Cw | @VNNKannada (was @VijayNewsKannada) · UCU6Jmy4g_BcI4o7QvPehLdg |
| Google account | same Google login – always check the active channel name in Studio before any change | same |
| Live broadcast | Studio → Live → current English stream (since 29 Nov 05:45: PquYBwVYw8g) | its own broadcast |
| YouTube stream key file (on a server) | `~/.vijaynews_en_streamkey` | `~/.vijaynews_streamkey` |
| Code folder (GitHub repo jpjaytheertha-hash/vijay-news-server) | `english/` | `kannada/` (cloud copy) – the live Kannada system still runs on the Mac: `/Volumes/One Touch/VijayNews/vijay-news/` |
| Mac folder | `/Volumes/One Touch/VijayNews/English/` (backup only) | `/Volumes/One Touch/VijayNews/vijay-news/` |
| Render workflow | `english-render.yml` | `kannada-render.yml` (+ `kannada-voice.yml`) |
| Release (live files) | `english-live` | `kannada-live` (+ `kannada-voice`) |
| Voice | Microsoft en-IN-NeerjaExpressive (no key) · optional Google Gemini key: GitHub secret **`GEMINI_EN_KEY`**, file `~/.vijaynews_en_gemini_key` | Google Gemini "Puck": GitHub secret **`GEMINI_KEY`**, Mac files `~/.vijaynews_gemini_key`…`key4` |
| Pixabay pictures | GitHub secret **`PIXABAY_KEY`** – shared (free key, same for both; file `~/.vijaynews_pixabay_key`) | shared |
| Stream service (Oracle) | `vijaynews-stream@english` → files in `~/vn-stream/english/` | `vijaynews-stream@kannada` (when moved) → `~/vn-stream/kannada/` |
| Rulebook | `english/CHANNEL_RULES.md` · project "Vijay News English" doc `claude/channel-rules.md` | Mac `CHANNEL_RULES.md` · project "Vijay News Kannada" |

## Oracle Cloud (one tenancy "vijaymelpal", Hyderabad, Always Free only – ₹0, never Pay As You Go)
| Server | Shape | Use |
|---|---|---|
| `vijay-news-stream` · 129.225.114.117 | VM.Standard.E2.1.Micro (Always Free) | streams **English** now (copies the video, no clock) |
| `vijay-news-a1` (being created – the micro server retries every 3 min, 24x7: service `vijaynews-a1-retry`, log `~/a1.log`, result `~/A1_IP` on the micro; its own Oracle API key, ₹0) | VM.Standard.A1.Flex 4 OCPU / 24 GB (Always Free) | English stream WITH live clock; has room for Kannada too (its own `@kannada` service, its own key file) |
SSH key for both: Cloud Shell `~/.ssh/vn_micro`. Billing watch: scheduled task "Oracle Cloud ₹0 billing watch" (Mondays).

## Rules for any change
- Before touching a key, a Studio page or a server, say which channel it is for; check the channel name on screen.
- One key file / secret per channel as above – never reuse the English stream key for Kannada or the other way round.
- Restarting a stream service: `sudo systemctl restart vijaynews-stream@english` (or `@kannada`) – it goes live again within seconds.
