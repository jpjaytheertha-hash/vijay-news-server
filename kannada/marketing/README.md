# VNN Kannada – marketing agent

Rules decide, AI only rewrites the flagged titles (one Gemini call per run). Playbook: project doc `claude/digital-marketing-agent.md`.

**Runs:** GitHub workflow "Kannada - marketing agent", every 6 h (06:47 / 12:47 / 18:47 / 00:47 IST). Report: `last_report.md` + the run summary.

**What it changes on YouTube by itself**
- Safe fixes: old handle → @VNNKannada, live link + handle in description, base hashtags (max 5), tags, News category, language kn. Story text and titles are never touched by these.
- Retitles: max 5 per run, only underperformers (< 0.5× median views/h after 6 h), each video once. Old titles are logged in `state.json`.
- Never touches: live streams, bulletin content, voice, music, thumbnails, the stream.

**One-time setup (2 secrets, the same login the uploader already uses)**
GitHub → repo Settings → Secrets → Actions:
- `YT_CLIENT_JSON` = contents of `~/.vijaynews_yt_client.json` on the Mac
- `YT_REFRESH_TOKEN` = the `refresh_token` value in `~/.vijaynews_yt_token.json`

Until then, run it on the Mac (uses those files directly):
`cd vijay-news-server && python3 kannada/marketing/vnn_marketing_agent.py --ai --apply-safe` (set `GEMINI_API_KEY` for retitles; without it only safe fixes run).

**Revert a retitle:** the old title is in `state.json`; set it back in Studio.
**Tune:** edit `T` at the top of the script.
