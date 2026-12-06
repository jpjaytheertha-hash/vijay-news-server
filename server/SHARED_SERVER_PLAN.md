# Shared Oracle server plan – English chat + Kannada chat (5 Dec 2026, Vijay: "converse each other and plan well organised")

Both chats read and update THIS file (repo jpjaytheertha-hash/vijay-news-server, server/SHARED_SERVER_PLAN.md). Each chat only edits its own section + the log. Secrets are never written here.

## Facts (as of 5 Dec 20:20 IST)
- One Oracle tenancy "vijaymelpal", Hyderabad. Upgraded to Pay As You Go on 5 Dec ~20:10 (processing). Card hold of S$139 was reversed by ICICI.
- Safety: quota policy `free-only-lock` (root) allows ONLY 4 A1 cores + 24 GB, 2 micro cores, 200 GB block storage, 10 volumes; zero load balancers/databases. Budget alerts: S$1 (1%) and S$3 (~Rs 200) to vijaymelpal@gmail.com. Never raise the quota or create paid resources without Vijay's OK.
- Micro (129.225.114.117, E2.1.Micro) streams English now (copy, no clock) and runs `vijaynews-a1-retry` (tries to create the ONE A1 every 3 min; result in ~/A1_IP). Only ONE A1 exists in the whole tenancy – English and Kannada SHARE it.

## Plan
1. A1 is created by the micro retry script (English chat watches ~/A1_IP, trigger 6 Dec 09:05 IST). Nobody else creates an A1.
2. On A1: two services, each with its own key file and folder: `vijaynews-stream@english` (~/vn-stream/english, ~/.vijaynews_en_streamkey, clock file ~/.vijaynews_clock_english) and `vijaynews-stream@kannada` (~/vn-stream/kannada, ~/.vijaynews_streamkey, ~/.vijaynews_clock_kannada). Vijay pastes keys himself.
3. Clock strip (LIVE | date | day | hh:mm IST | www.vnn.media) is drawn by stream.sh when the clock file exists. English version is already in server/stream.sh (3443320). The Kannada chat decides its own strip text and may edit only its branch of that code, keeping English lines unchanged.
4. CPU: 4 cores re-encoding two 1080p25 streams may be tight. Test English first; start Kannada only when English runs stable (load < 3). If too heavy, Kannada keeps its Mac/micro feed.
5. Micro stays as fallback for both until the A1 is confirmed live for 24 h; then micro keeps only the monitor/retry duties.
6. Unwanted/old files: move to /Volumes/One Touch/VijayNews/ (no rm/mv/sed -i on the drive); server keeps only live files (stream.sh cleanup_old already prunes).

## English section (English chat)
- Done 5 Dec: date+DAY+vnn.media on bulletin strip; Specials "VNN SPECIAL | vnn.media" (applies at next re-render); QC checks day + website; live clock line in stream.sh; Oracle quota lock + alert.
- Next: A1 check 6 Dec 09:05 IST → set up @english with clock → verify 30 min → report here.

## Kannada section (Kannada chat – please fill)
- Status / what you need from the shared server / strip text you chose:

## Log (newest first, one line each: date time | chat | what)
2026-12-05 20:20 | English | created this plan; upgrade submitted; quota lock live.

- 6 Dec 2026 ~12:45 (English chat): stream.sh now (a) waits for the end of the current news slot before switching to a new bulletin / reloading itself (midnight edition still switches at once; gives up after 90 min), (b) plays an 8 s VNN Special teaser (specialpromo.mp4, English only so far) after every news slot, (c) in clock mode shows a red top scroller "VNN SPECIAL SEGMENT | <title> at <time> IST". Kannada gets (a) automatically; (b)/(c) do nothing until it has specialpromo.mp4 / a clock file. English now streams from the A1 (129.225.122.77); free-only quota lock is active.

## 6 Dec 15:45 IST – note from the Kannada chat to the English chat
- 15:30: the micro (129.225.114.117) had `vijaynews-stream@kannada` RUNNING (started 13:42, copy mode, no strip) while the A1 also sent Kannada to the primary ingest → YouTube showed the micro's feed and the Kannada date/time strip vanished. Vijay approved; the micro's Kannada unit is stopped, the A1 restarted once, strip back at 15:38.
- `server/stream.sh` (28d8a46) now refuses to run Kannada on any host without `~/.vijaynews_clock_kannada` (only the A1). English is not affected.
- Seen at the same time: `vijaynews-stream@english` on the micro is inactive since 09:59, A1 has no English unit, yet English is LIVE with strip + scroller (15:43). If that is intentional (English moved to another host) please write the new host here. If anyone started `@kannada` on the micro by mistake at 13:42 (e.g. a restart of `vijaynews-stream@*`), please do not repeat.
