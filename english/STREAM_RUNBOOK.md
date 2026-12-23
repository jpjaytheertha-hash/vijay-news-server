# Live-stream reliability runbook (English + Kannada)

Written 5 Dec 2026 after the English stream sat dead for ~5 h (YouTube ended the broadcast, ffmpeg kept pushing, nobody was told).

## Protection layers (all free)
1. **systemd** `vijaynews-stream@<ch>` – Restart=always, RestartSec=15: restarts if ffmpeg/script dies.
2. **stream.sh progress watchdog** – restarts ffmpeg if progress.txt stalls.
3. **stream.sh YouTube watchdog** (new) – every ≥55 s after 15 min of uptime it asks YouTube if the channel is LIVE. 3 consecutive "OFFLINE" -> logs `WATCHDOG`, stops, **waits 90 s** (a 1 s or 45 s gap can leave YouTube stuck on "Preparing stream"; 90 s worked on 5 Dec), starts. Unclear answers count as fine.
4. **stream-monitor workflow** (new, GitHub Actions, off-server) – every 15 min checks both channels; offline twice -> opens issue "LIVE STREAM OFFLINE: <ch>" (GitHub emails Vijay), closes it when live again. If the server itself dies, this is the layer that still tells us.
5. **Server self-update** – stream.sh pulls origin/main (fetch+reset fallback). So a bad commit to server/ reaches the live server within ~30 min.

## Rules for changing anything that touches the stream
- Never edit `server/stream.sh`, the systemd unit or playlist logic without `bash -n` and a dry read of the diff; remember it auto-deploys to the live server.
- One channel at a time; never touch the other channel's service/key. Kannada files are not edited from English work.
- Restart only with a gap: `stop; sleep 90; start`. Never quick stop/start.
- Do not restart in the middle of a bulletin switch unless the stream is actually down.
- Check after any change: `systemctl is-active`, `tail ~/vn-stream/<ch>/stream.log`, and the public check below.

## Credentials (never in git, chat, logs or captions)
- Stream keys live only on the server: `~/.vijaynews_<ch>_streamkey` (+ X/Facebook side keys). Only Vijay pastes/rotates them. Claude never reads, prints or changes them.
- Rotating a YouTube key = stream down until the server file is updated: do it only at a quiet hour, update the file, then restart with the 90 s gap.
- Oracle sign-in, SSH key `~/.ssh/vn_micro`, Google/YouTube/Facebook/X/Instagram logins: Vijay only. Oracle stays Always-Free, ₹0 (never Pay As You Go).
- Keep a second owner/recovery method on the YouTube, Google and Oracle accounts (Vijay to set up; check quarterly).
- Facebook/X side keys expire or get revoked: the tee uses `onfail=abort` only for the YouTube leg, so a dead side leg must not stop YouTube.

## Checks
- Public: `https://www.youtube.com/@VNNenglish/live` and `@VNNKannada` -> `"isLiveNow":true`.
- Server (Oracle Cloud Shell, then `ssh -i ~/.ssh/vn_micro ubuntu@129.225.114.117`): `systemctl is-active vijaynews-stream@english`; `grep WATCHDOG ~/vn-stream/english/stream.log | tail`; `cat ~/vn-stream/english/progress.txt | tail -12`.
- Weekly: GitHub issues list (any open LIVE STREAM OFFLINE?), Oracle account still active, free-tier instance running, disk not full (`df -h`).

## If it is down
1. Open issue says offline? Check server service + progress (above).
2. Service active, progress moving, YouTube offline -> watchdog should handle within ~15 min. Faster: `sudo systemctl stop vijaynews-stream@<ch>; sleep 90; sudo systemctl start vijaynews-stream@<ch>`.
3. Studio stuck on "Preparing stream" after a healthy reconnect -> repeat step 2 once; do not delete broadcasts.
4. Service not active -> `journalctl -u vijaynews-stream@<ch> -n 50`; fix cause, then start.
5. Server unreachable/Oracle locked -> Vijay signs in to Oracle; nothing else needed from him.
- Known quirk: while no broadcast is live, `/live` resolves to the stale scheduled event G4nS0pck5lQ (1 Dec Lok Sabha). Leave it unless Vijay says delete.
- Planned: move English to the Oracle A1 server when capacity appears (checked daily 09:05 IST); keep micro running until A1 is confirmed live.

## Gapless programme switching (18 Dec 2026) – English, opt-in
- `server/stream.sh`: with the file `~/.vijaynews_gapless_english` on the stream server, one encoder (strip + scroller -> YouTube) stays connected and only a copy-only feeder is replaced at each news-slot switch (pipe `feed.ts`, timestamps continue via `-output_ts_offset`). No reconnect = no YouTube "not receiving enough video" warning. Tested in a sandbox with three switches: no video/audio gap over 0.15 s.
- Enable: `ssh -i ~/.ssh/vn_micro ubuntu@129.225.122.77 'touch ~/.vijaynews_gapless_english'`; disable: `rm` the same file (next restart goes back to the old way). Log lines: "gapless encoder started" / "gapless: feeder replaced". Kannada is untouched.

## Gapless mode FAILED on its first real start (19 Dec 2026 20:58) – DO NOT re-enable until fixed
With `~/.vijaynews_gapless_english` set, the encoder started at 20:58, progress ran at 1x and Studio showed signal "Excellent", but the broadcast never played (loading, nothing live) for 18 min. Flag removed and the stream restarted with a 180 s gap at ~21:13 -> live again 21:16. Cause not yet found (suspect the pipe/-output_ts_offset feed giving YouTube no valid keyframes). Test it only on a spare stream key, never on the live channel.

## Time stamp "gone again" = a SECOND sender on the same key (20 Dec 2026 16:26)
Symptom: the LIVE | date | time strip disappears and comes back (09:16 gone, 12:40 back, 16:22 gone). The A1 (129.225.122.77) ffmpeg had the strip all the time, but the old micro (129.225.114.117) was running `vijaynews-stream@english` in copy mode (no strip) on the same key; YouTube alternated feeds. Fix: `sudo systemctl stop && disable vijaynews-stream@english` on the micro; stream.sh now refuses to run any channel on a host without ~/.vijaynews_clock_<channel>. English streams ONLY from the A1.

## 21 Dec 2026 – offline 02:54–09:20 IST with the encoder running (X side output suspected)
- Symptom: ffmpeg healthy (speed 1x, sending), YouTube showed the channel OFFLINE, watchdog reconnected every ~18 min (90 s gap) for 6 h without effect.
- Back live after: X side output switched off (`mv ~/.vijaynews_en_x_stream{,.off}`) + 180 s gap restart. Two changes at once, so the exact cause is unproven; both are now hardened.
- Hardening (commit after e3ac3b7): side outputs (X / Facebook) now run through their own FIFO thread (`use_fifo=1`, drop on overflow, auto-recover) so a hung side connection cannot stall YouTube; English watchdog reconnect gap default 90 s -> 180 s (`VN_YT_RECONNECT_GAP`).
- To re-enable X later: `mv ~/.vijaynews_en_x_stream.off ~/.vijaynews_en_x_stream`, then the safe restart (stop; sleep 180; start). Watch YouTube for an hour.

## 23 Dec 2026 – third offline-with-healthy-encoder day; watchdog now does a FULL service restart (English)
- Outages with ffmpeg healthy at 1x and YouTube OFFLINE: 21 Dec 02:54 IST, 22 Dec ~09:00 IST, 22 Dec ~23:15 IST. X side output was OFF for the last one, so X is not the only cause.
- Pattern: the in-process watchdog reconnect (stop ffmpeg, sleep, start ffmpeg inside the same stream.sh) never recovered it (reconnects every ~20 min for hours). Every manual FULL restart (`systemctl stop; sleep 180; systemctl start`) recovered it within ~5 min.
- Change: for English the watchdog now does stop_stream, sleeps 180 s, then `exit 0`; systemd (Restart=always, RestartSec=15) starts a fresh stream.sh. Log line: "WATCHDOG: full service restart". Expected outage per incident: ~10 min instead of hours.
- Root cause still unproven (YouTube-side "Preparing stream"/no broadcast state suspected). Next time, BEFORE restarting: YouTube Studio > Go live > Stream: note the status/health text; and grab `grep -E "^2026-12-DD HH" ~/vn-stream/english/stream.log` for the hour before onset.
- ONSET FOUND (22 Dec, from stream.log): 20:42 IST "stream dropped – restarting in 45 s" (ffmpeg died during the 8 PM Special airtime), 45 s in-process restart -> YouTube stuck (no live) for 12 h while every 180 s in-process watchdog reconnect also failed. Same as 18 Dec ("Preparing stream"). So the trigger is: ffmpeg/RTMP drop -> in-process restart -> YouTube stuck. Now English handles drops (and hung-connection) with the FULL service restart too (stop 180 s, exit 0). Still unknown: why ffmpeg dropped at 20:42 (loglevel error shows nothing in the grep; check the journal/stream.log lines right before a drop).

## 23 Dec 2026 – X livestream via a LOCAL RELAY (isolated from YouTube)
- Encoder (stream.sh) adds ONE output when `~/.vijaynews_en_x_relay` exists: MPEG-TS copy to udp://127.0.0.1:23456 (own fifo thread, onfail=ignore, drops if unread). `server/x_local_relay.sh` (service `vijaynews-xrelay@english`) copies it to X with `-c copy` (no re-encode). X key lives ONLY in `~/.vijaynews_en_x_relay` (line1 URL, line2 key); stream.sh just tests that the file exists. The old `~/.vijaynews_en_x_stream` (X inside the encoder's tee) must stay absent/.off.
- Tested locally: main completes in full when no listener, a late-joining listener, and an 8 s frozen listener; relay received the stream (-c copy, aac_adtstoasc). The removed `x_relay.sh` pulled from YouTube and was blocked ("confirm you're not a bot").
- FOUND while testing: the 21 Dec FIFO side-output options used `\\:` in the script = ONE backslash to tee -> mpegts/flv rejected `attempt_recovery` -> "Slave muxer failed, continuing with 1/2 slaves": X/Facebook side outputs were silently NOT starting from 21 Dec. Fixed to `\\\\:` (two backslashes reach tee). If Kannada has a Facebook side output it was affected too and is restored by this fix.
- Enable: see Vijay's command in chat (mv key, install unit, 180 s-gap restart, X Live Studio). Disable: `sudo systemctl disable --now vijaynews-xrelay@english; mv ~/.vijaynews_en_x_relay ~/.vijaynews_en_x_stream.off` (the encoder then drops the udp output at its next restart).
