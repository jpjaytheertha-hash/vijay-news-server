#!/bin/bash
# Vijay News – STREAM-ONLY 24x7 loop for a tiny free Oracle server (VM.Standard.E2.1.Micro, Always Free).
# The videos are made in the cloud by GitHub Actions and published as release assets; this script only
# downloads the newest bulletin.mp4 + promo.mp4 and relays them to YouTube WITHOUT re-encoding (almost no CPU).
#   usage: stream.sh english   (release "english-live", key ~/.vijaynews_en_streamkey)
#          stream.sh kannada   (release "kannada-live", key ~/.vijaynews_streamkey) – for later
# Keeps only the current files on disk (old ones are removed after each switch) → a few hundred MB per channel.
CH="${1:-english}"
REPO="${VN_REPO:-jpjaytheertha-hash/vijay-news-server}"
case "$CH" in
  english) KEYFILE="$HOME/.vijaynews_en_streamkey" ;;
  kannada) KEYFILE="$HOME/.vijaynews_streamkey" ;;
  *) echo "unknown channel $CH"; exit 1 ;;
esac
DIR="$HOME/vn-stream/$CH"; mkdir -p "$DIR"; cd "$DIR" || exit 1
exec >> stream.log 2>&1
API="https://api.github.com/repos/$REPO/releases/tags/$CH-live"
[ -s "$KEYFILE" ] || { echo "$(date '+%F %H:%M') no stream key for $CH – run: bash ~/vijay-news-server/server/stream_keys.sh $CH"; sleep 300; exit 1; }
# Vijay, 6 Dec 15:30 "time stamp and day date disappears": the micro server (no clock marker) started a Kannada encoder that sent
# the same primary ingest as the A1 – YouTube showed the copy feed with no strip. Kannada may only be sent by a host that draws
# the LIVE | date | time strip (marker ~/.vijaynews_clock_kannada = the A1). Any other host refuses to start.
if [ ! -f "$HOME/.vijaynews_clock_$CH" ]; then
  # Vijay, 20 Dec 2026 16:26 "time stamp is again gone": the old micro (129.225.114.117) was found running vijaynews-stream@english in
  # plain copy mode (no strip) on the SAME key as the A1 - YouTube alternated between the two feeds. Now English refuses too.
  echo "$(date '+%F %H:%M') REFUSED: this host has no clock strip marker – only the A1 may send the $CH stream"; sleep 3600; exit 1
fi
# Video bitrate. Vijay, 20 Dec 2026 16:28: YouTube suggests 6800 Kbps for the English stream (it sent 12 Mbps CBR); "yes" to lowering it.
# English only; Kannada keeps 12 Mbps. Override per host with VN_VB / VN_VBB (e.g. 12M / 24M) in the service environment.
VB=12M; VBB=24M; [ "$CH" = english ] && { VB=6800k; VBB=13600k; }; VB=${VN_VB:-$VB}; VBB=${VN_VBB:-$VBB}
URL_A="rtmp://a.rtmp.youtube.com/live2/$(cat "$KEYFILE")"
URL_B="rtmp://b.rtmp.youtube.com/live2?backup=1/$(cat "$KEYFILE")"
URL="$URL_A"; ING=primary; ING_WANT=primary; ING_AT=0
# Vijay, 30 Nov 18:44 "Date time stamp is still not reflecting, make it go live asap": the Mac (GO_LIVE_CLOUD.command)
# draws the LIVE | date | time strip and feeds YouTube's PRIMARY ingest; this server then feeds the BACKUP ingest, so
# YouTube falls over to it by itself if the Mac stops (29 Nov 21:03 the Mac stalled and the broadcast ENDED).
# Switch = repo file server/ingest_<ch>.txt "backup <epoch>" (read every ~3 min, applied within 20 s of <epoch>).
# No file / "primary" → this server feeds primary as before.
ingest_flag() {
  local l; l=$(curl -fsS --http1.1 -m 15 "https://raw.githubusercontent.com/$REPO/main/server/ingest_$CH.txt?t=$(date +%s)" 2>/dev/null | head -1)
  set -- $l
  if [ "$1" = backup ] && [[ "$2" =~ ^[0-9]+$ ]]; then ING_WANT=backup; ING_AT=$2
  elif [ -n "$l" ] || curl -fsS -o /dev/null -m 15 "https://raw.githubusercontent.com/$REPO/main/server/stream.sh" 2>/dev/null; then ING_WANT=primary; ING_AT=0; fi
}
ingest_now() { if [ "$ING_WANT" = backup ] && [ "$(date +%s)" -ge "$ING_AT" ]; then echo backup; else echo primary; fi; }
# Vijay, 30 Nov: "on some accounts profiles show LIVE – do it for us also" → the same feed also goes live on X
# (@VijayNews24x7, Live Studio RTMP source). Optional: only when Vijay has saved the X server URL + key with
# stream_keys.sh x-english. X is a side output (onfail=ignore): if X drops, YouTube keeps streaming untouched.
XFILE="$HOME/.vijaynews_${CH:0:2}_x_stream"
# Vijay, 30 Nov 07:57: the same feed also LIVE on the Facebook Page (stream_keys.sh fb-english → persistent key).
# Facebook ends a live video after 8 hours, so with Facebook on, the stream reconnects every ~7 h 40 min (a new
# Facebook live post starts on the same persistent key; YouTube blips ~2 s).
FBFILE="$HOME/.vijaynews_${CH:0:2}_fb_stream"
SIDES=""
for SF in "$XFILE" "$FBFILE"; do
  if [ -s "$SF" ]; then
    SU="$(sed -n 1p "$SF" | tr -d '\r')"; SK="$(sed -n 2p "$SF" | tr -d '\r')"
    SIDES+="|[f=flv:flvflags=no_duration_filesize:onfail=ignore:use_fifo=1:fifo_options=drop_pkts_on_overflow=1\\\\:attempt_recovery=1\\\\:recovery_wait_time=5]${SU%/}/$SK"   # 21 Dec: own FIFO thread, so a hung X/Facebook connection can never stall the YouTube output
  fi
done
# Vijay, 23 Dec 2026 16:09 ("any alternative so that youtube live doesn't get affected"): X via a LOCAL RELAY. When ~/.vijaynews_<ch>_x_relay exists,
# the encoder only adds ONE extra output: an MPEG-TS copy on 127.0.0.1 (UDP, own fifo thread, onfail=ignore, drops when nobody reads). A separate service
# (server/x_local_relay.sh, vijaynews-xrelay@.service) copies that to X WITHOUT re-encoding. If X hangs, only the relay suffers - YouTube never notices.
# This file is only TESTED FOR EXISTENCE here; the X key inside is read by the relay alone. (Escaping: tee needs \\: twice - tested 23 Dec.)
XRELAY="$HOME/.vijaynews_${CH:0:2}_x_relay"
[ -s "$XRELAY" ] && SIDES+="|[f=mpegts:onfail=ignore:use_fifo=1:fifo_options=drop_pkts_on_overflow=1\\\\:attempt_recovery=1\\\\:recovery_wait_time=1]udp://127.0.0.1:${VN_XRELAY_PORT:-23456}?pkt_size=1316"
set_out() {
  [ "$ING" = backup ] && URL="$URL_B" || URL="$URL_A"
  OUT=(-f flv "$URL")
  [ -n "$SIDES" ] && OUT=(-map 0:v -map 0:a? -tag:v 7 -tag:a 10 -f tee "[f=flv:flvflags=no_duration_filesize:onfail=abort]$URL$SIDES")
}
set_out
FB_MAX=27600
PROG="$DIR/progress.txt"; PID=""; CUR=""
# Vijay, 5 Dec 2026 10:23 "live stream is affected, check and put a permanent solution": ffmpeg can keep running (progress file
# moving, service "active") while YouTube has ENDED the broadcast – the stall check above cannot see that, so the stream stayed
# off air for hours (4 Dec ~10:32, 5 Dec morning). WATCHDOG: once a minute ask YouTube's public /live page whether the channel is
# live. Offline 3 checks in a row (after a 15-minute grace for YouTube to start a new broadcast) → reconnect. Anything unclear
# (page error, no data) counts as "fine", so the watchdog never restarts a healthy stream. Backs off: at most one reconnect
# per grace period, and a log line each time (grep "WATCHDOG" ~/vn-stream/<ch>/stream.log).
case "$CH" in english) YT_CH=UCxjASXuE7XMOMKaCPmML0Cw ;; kannada) YT_CH=UCU6Jmy4g_BcI4o7QvPehLdg ;; esac
YT_BAD=0; YT_LAST=0; YT_GRACE=${VN_YT_GRACE:-900}
yt_offline() {   # returns 0 only when YouTube clearly says the channel's /live is offline
  local h; h=$(curl -fsSL -m 25 -A "Mozilla/5.0" -H "Accept-Language: en" -b "CONSENT=YES+1; SOCS=CAI" "https://www.youtube.com/channel/$YT_CH/live" 2>/dev/null | head -c 3000000) || return 1
  [ -n "$h" ] || return 1
  case "$h" in *'"isLiveNow":true'*|*'"isLive":true'*) return 1 ;; esac
  case "$h" in *LIVE_STREAM_OFFLINE*|*'"isLiveNow":false'*) return 0 ;; esac
  # 18 Dec 2026: English sat dead 16:24→17:12 IST ("Preparing stream") – in that state /live is just the plain channel page
  # (canonical = /channel/<id>, no watch?v=, none of the flags above), which used to count as "unclear = fine". It is OFFLINE.
  case "$h" in *'rel="canonical" href="https://www.youtube.com/channel/'*) return 0 ;; esac
  return 1
}

# fetch(): download a release asset if its id changed → file <name>_<id>.mp4 ; prints the local file name
fetch() {   # $1 = asset name (bulletin.mp4 | promo.mp4)
  local id url f
  id=$(jq -r --arg n "$1" '.assets[] | select(.name==$n) | .id' release.json 2>/dev/null)
  # an AI promo taken OFF the release is taken off air (Vijay, 29 Nov 19:17 "remove aipromo1") – no fallback to the old copy
  if { [ -z "$id" ] || [ "$id" = "null" ]; } && [[ "$1" == aipromo* ]] && jq -e '.assets' release.json > /dev/null 2>&1; then return; fi
  [ -z "$id" ] || [ "$id" = "null" ] && { ls -t "${1%.mp4}"_*.mp4 2>/dev/null | head -1; return; }
  f="${1%.mp4}_$id.mp4"
  if [ ! -s "$f" ]; then
    url=$(jq -r --arg n "$1" '.assets[] | select(.name==$n) | .browser_download_url' release.json)
    # Vijay, 10 Dec 2026 20:23 ("the live buffers in between"): a 800-940 MB Special downloaded at full speed while the encoder runs can starve it
    # (disk + CPU + network). Download at lowest CPU/disk priority and capped at ~6 MB/s so the encoder always wins.
    if nice -n 19 ionice -c 3 curl -fsSL --http1.1 --limit-rate "${VN_DL_RATE:-6M}" --retry 5 --retry-all-errors --retry-delay 5 -m 3600 -o "$f.part" "$url" && ffprobe -v error -show_entries format=duration -of csv=p=0 "$f.part" > /dev/null; then
      mv "$f.part" "$f"; echo "$(date '+%F %H:%M') downloaded $f ($(du -h "$f" | cut -f1))" >&2
    else rm -f "$f.part"; ls -t "${1%.mp4}"_*.mp4 2>/dev/null | grep -v "$f" | head -1; return; fi
  fi
  echo "$f"
}
refresh() {
  curl -fsS --http1.1 --retry 3 -m 30 -H "Accept: application/vnd.github+json" "$API" -o release.json.new && mv release.json.new release.json
  ingest_flag
  B=$(fetch bulletin.mp4); P=$(fetch promo.mp4); P2=$(fetch promo2.mp4); WC=$(fetch wish.mp4); CV=$(fetch civic.mp4); C1=$(fetch civic1.mp4); C2=$(fetch civic2.mp4); C3=$(fetch civic3.mp4)
  A1=$(fetch aipromo1.mp4); A2=$(fetch aipromo2.mp4); A3=$(fetch aipromo3.mp4); EH=$(fetch ehpromo.mp4); SP=$(fetch specialpromo.mp4); BNP=$(fetch bnpromo.mp4); BNI=$(fetch bnintro.mp4); SUPP=$(fetch supportpromo.mp4); NYC=$(fetch nycard.mp4)
  # Vijay, 10 Dec 2026: "National and International News" = science1..3.mp4 (20-30 min each, no politics/state news), taking turns after EVERY regular
  # bulletin on both channels (round rotation: bulletin, part 1, bulletin, part 2 …). Daily edition: a part airs only while its release asset is
  # < 36 h old (VN_SCIENCE_MAX_AGE), so a stale part never airs; no part -> nothing changes.
  SC1=""; SC2=""; SC3=""; local sn_ su_ st_
  for sn_ in 1 2 3; do
    su_=$(jq -r --arg n "science$sn_.mp4" '[.assets[]? | select(.name==$n) | .updated_at][0] // empty' release.json 2>/dev/null)
    [ -n "$su_" ] || continue
    st_=$(date -d "$su_" +%s 2>/dev/null); [ -n "$st_" ] && [ $(( $(date +%s) - st_ )) -le "${VN_SCIENCE_MAX_AGE:-129600}" ] && printf -v "SC$sn_" '%s' "$(fetch science$sn_.mp4)"
  done
  # Vijay, 2 Dec 2026: "30 mins story … as a back up … one in every 2 hours" – VNN Special explainers feature1..14.mp4
  # (20:16: "play these specials every 2 hours once, each on a rotation basis. create 1 per day")
  # (english/features/, workflow english-features.yml). Each is ~1.7 GB, so at most ONE new one is downloaded per
  # refresh (the loop must not stall for long); a feature taken off the release is taken off air.
  FT=(); FDL=0; local n_ fx_
  local FMIN; FMIN=$(curl -fsS --http1.1 -m 15 "https://raw.githubusercontent.com/$REPO/main/server/feature_min_date.txt?t=$(date +%s)" 2>/dev/null | head -1 | tr -d '\r '); [ -n "$FMIN" ] || FMIN=0
  for n_ in $(seq 1 14); do
    # Vijay, 5 Dec 15:46 "yes" (Specials showed 03-12 in the strip): a feature older than server/feature_min_date.txt is
    # kept OFF AIR until its re-render (newer asset) replaces it; the release itself is not touched.
    fx_=$(jq -r --arg n "feature$n_.mp4" --arg m "$FMIN" '.assets[] | select(.name==$n and .updated_at >= $m) | .id' release.json 2>/dev/null)
    [ -z "$fx_" ] || [ "$fx_" = null ] && continue
    # Vijay, 29 Dec 2026 13:11: an old Bengaluru News edition may air at most T+1 day (T = the IST day it was rendered); from T+2 the
    # slot stays off air until a fresh edition replaces it (claude/bengaluru-old-edition-max-1-day-29dec.md).
    if [ "$CH" = kannada ] && [ "$n_" = "${VN_BENGALURU_SLOT:-9}" ]; then
      local bua_ bud_; bua_=$(jq -r --arg n "feature$n_.mp4" '.assets[] | select(.name==$n) | .updated_at' release.json 2>/dev/null)
      bud_=$(TZ=Asia/Kolkata date -d "$bua_" +%F 2>/dev/null)
      if [ -n "$bud_" ] && [[ "$bud_" < "$(TZ=Asia/Kolkata date -d yesterday +%F)" ]]; then echo "$(date '+%F %H:%M') Bengaluru News edition of $bud_ is older than T+1 day - off air until a fresh one"; continue; fi
    fi
    # Vijay, 8 Dec 2026: "play these on round rotation mode, as these are good and must show it to all watchers. keep this
    # active for 1 to 2 weeks" – English only: a Special stays in the round rotation for VN_FEATURE_DAYS (14) days from its
    # "made" date (english/features/N_*.json; a facts refresh keeps the date), or until "active": false; then it goes off air
    # by itself and the daily task reuses the slot. Kannada stream unchanged.
    # Vijay, 9 Dec 2026 (Kannada, "same rule as the English channel … keep that for 1 week"): the Kannada stream follows
    # the same rule with a 7-day window (VN_FEATURE_DAYS overrides).
    # Vijay, 14 Dec 2026 (English): "the old ones which are played for more than a week go offline and sit in YouTube video
    # uploads only. new one come and replace the rotation plays" -> English window 7 days too (+1 day grace below).
    # Fix 14 Dec: English "made" is "11 Dec 2026"; the old ${fm_%% *} kept only "11" (= today 11:00), so English Specials
    # never expired. ISO dates ("2026-12-09 r1", Kannada) still use the first word; other dates drop a " (...)" note.
    if [ "$CH" = english ] || [ "$CH" = kannada ]; then
      local fj_ fm_ fa_ fd_; fd_=${VN_FEATURE_DAYS:-$([ "$CH" = kannada ] && echo 6 || echo 7)}   # Vijay, 2 Jan 2027: Kannada Specials expire in 6-7 days (6 + 1 day grace); English unchanged
      fj_=$(ls "$HOME"/vijay-news-server/$CH/features/${n_}_*.json 2>/dev/null | head -1)
      if [ -n "$fj_" ]; then
        fa_=$(jq -r 'if .feature.active == false then "false" else "true" end' "$fj_" 2>/dev/null); fm_=$(jq -r '.feature.made // empty' "$fj_" 2>/dev/null)
        [ "$fa_" = false ] && continue
        fm_=${fm_%% (*}; [[ $fm_ =~ ^[0-9]{4}- ]] && fm_=${fm_%% *}
        fm_=$(date -d "$fm_" +%s 2>/dev/null) && [ $(( $(date +%s) - fm_ )) -gt $(( fd_ * 86400 + 86400 )) ] && continue
      fi
    fi
    if [ -s "feature${n_}_$fx_.mp4" ]; then FT+=("feature${n_}_$fx_.mp4")
    elif [ $FDL -eq 0 ]; then FDL=1; fx_=$(fetch "feature$n_.mp4"); [ -n "$fx_" ] && FT+=("$fx_")
    else fx_=$(ls -t feature${n_}_*.mp4 2>/dev/null | head -1); [ -n "$fx_" ] && FT+=("$fx_"); fi
  done
  # Vijay, 29 Nov: the date must change at midnight. The midnight edition (rendered ~23:35 with TOMORROW's date)
  # is downloaded early but held until that date begins, then switched in at once (checked every ~20 s).
  HELD=""; HOLD_UNTIL=""
  local bdu bd; bdu=$(jq -r '.assets[] | select(.name=="bulletin_date.txt") | .browser_download_url' release.json 2>/dev/null)
  if [ -n "$bdu" ] && [ "$bdu" != "null" ]; then
    bd=$(curl -fsSL --http1.1 -m 20 "$bdu" 2>/dev/null | head -c 10)
    if [ -n "$bd" ] && [[ "$bd" > "$(date +%F)" ]] && [ -n "$CUR" ] && [ -s "${CUR%%|*}" ]; then
      HELD="$B"; HOLD_UNTIL="$bd"; B="${CUR%%|*}"
    fi
  fi
}
vdur() { [ -n "$1" ] && ffprobe -v error -show_entries format=duration -of csv=p=0 "$1" 2>/dev/null | cut -d. -f1; }
# Vijay, 6 Dec 2026 12:25 "do not disturb the stream, wait until the entire one slot gets over and then patch the new bulletin":
# a new video / updated stream.sh no longer cuts the stream mid-slot. slot_bounds_calc writes the end time (seconds from the
# playlist start, exact ffprobe durations) of every news slot; boundary_wait waits for the next one (progress file out_time_us
# modulo the loop length) and then lets the switch happen. Gives up after VN_SWITCH_MAX_WAIT (default 90 min); the midnight
# edition (FORCE_SWITCH) still goes on air at once so the date changes at midnight.
PEND_SINCE=""; FORCE_SWITCH=""; NAP=20; RELOAD=""
slot_bounds_calc() {
  local -A D=(); local ln=0 acc=0 f pth ends; ends=" $(tr '\n' ' ' < "$DIR/slot_ends" 2>/dev/null) "
  : > "$DIR/slot_bounds"
  while IFS= read -r pth; do
    ln=$((ln+1)); f=${pth#file \'}; f=${f%\'}
    [ -n "${D[$f]}" ] || D[$f]=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f" 2>/dev/null || echo 0)
    acc=$(awk -v a="$acc" -v b="${D[$f]:-0}" 'BEGIN{printf "%.3f", a+b}')
    case "$ends" in *" $ln "*) echo "$acc" >> "$DIR/slot_bounds" ;; esac
  done < playlist.txt
  echo "$acc" >> "$DIR/slot_bounds"; echo "$acc" > "$DIR/loop_len"
}
boundary_wait() {   # 0 = switch/reload now; 1 = not yet (sets NAP)
  NAP=20
  [ -n "$FORCE_SWITCH" ] && return 0
  if [ -z "$PEND_SINCE" ]; then PEND_SINCE=$(date +%s); echo "$(date '+%F %H:%M') change pending – waiting for the current news slot to finish before switching"; fi
  [ $(( $(date +%s) - PEND_SINCE )) -gt ${VN_SWITCH_MAX_WAIT:-5400} ] && { echo "$(date '+%F %H:%M') waited too long for a slot end – switching now"; return 0; }
  [ -s "$DIR/slot_bounds" ] && [ -s "$DIR/loop_len" ] && [ -f "$PROG" ] || return 0
  local t r
  t=$(grep -a '^out_time_us=' "$PROG" | tail -1 | cut -d= -f2)
  case "$t" in ''|*[!0-9]*) return 0 ;; esac
  r=$(awk -v t="$t" -v L="$(cat "$DIR/loop_len")" 'BEGIN{p=t/1e6; if(L>0){p=p-int(p/L)*L}; best=L-p; while((getline b < ARGV[1])>0){ if(b-p>1 && b-p<best) best=b-p }; printf "%d", best+0.999}' "$DIR/slot_bounds")
  [ -n "$r" ] || return 0
  if [ "$r" -le 25 ]; then echo "$(date '+%F %H:%M') slot ends in ${r}s – switching then"; sleep "$r"; return 0; fi
  if [ "$r" -gt 45 ]; then NAP=20; else NAP=$(( r - 24 )); fi
  return 1
}
FTCUR=(); declare -A FDUR=()
# Vijay, 6 Dec 2026 ~13:30: "like on the kannada channel there is a dedicated 8PM slot, please do that way here also" (he
# chose "8 PM + repeats"): the NEWEST VNN Special premieres every day at 8 PM IST as its own programme; the other Specials
# keep repeating every ~FE news slots. ~100 min before 8 PM the playlist is rebuilt at a news-slot end (the boundary where
# server/prime_fill.py can fill the time to 8 PM best: whole news slots, one older Special, a few promos) so the premiere
# starts at 8 PM (±~1 min). English only (VN_PRIME_HOUR, empty = off; Kannada keeps its own schedule).
case "$CH" in english) PRIME_H=${VN_PRIME_HOUR-20} ;; *) PRIME_H=${VN_PRIME_HOUR-} ;; esac
PRIME_LEAD=${VN_PRIME_LEAD:-6000}; PRIME_DONE=""; PRIME_SKIP=0
prime_t8() { [ -n "$PRIME_H" ] && TZ=Asia/Kolkata date -d "$(TZ=Asia/Kolkata date +%F) $PRIME_H:00" +%s 2>/dev/null; }
newest_feature() {   # the Special with the newest release asset (highest asset id in its file name)
  local f id best="" bid=0
  for f in "$@"; do id=${f##*_}; id=${id%.mp4}; [[ "$id" =~ ^[0-9]+$ ]] || continue; [ "$id" -gt "$bid" ] && { bid=$id; best=$f; }; done
  echo "$best"
}
feature_title() {   # $1 = featureN_<id>.mp4 → title from <channel>/features/N_*.json (Kannada channel: the Kannada title)
  local slot=${1#feature}; slot=${slot%%_*}
  if [ "$CH" = kannada ]; then
    jq -r '.feature.title_kn // empty' "$HOME"/vijay-news-server/kannada/features/${slot}_*.json 2>/dev/null | grep -v '^$' | head -1
  else
    jq -r '.feature.title // empty' "$HOME"/vijay-news-server/english/features/${slot}_*.json 2>/dev/null | head -1
  fi
}
kn_daypart() {   # $1 = epoch → Kannada time of day + clock, e.g. "ರಾತ್ರಿ 8:00"
  local h m w; h=$(TZ=Asia/Kolkata date -d "@$1" +%-H); m=$(TZ=Asia/Kolkata date -d "@$1" +%M)
  if [ "$h" -lt 4 ]; then w="ರಾತ್ರಿ"; elif [ "$h" -lt 12 ]; then w="ಬೆಳಿಗ್ಗೆ"; elif [ "$h" -lt 16 ]; then w="ಮಧ್ಯಾಹ್ನ"; elif [ "$h" -lt 19 ]; then w="ಸಂಜೆ"; else w="ರಾತ್ರಿ"; fi
  [ "$h" -gt 12 ] && h=$((h - 12)); [ "$h" -eq 0 ] && h=12
  echo "$w $h:$m"
}
prime_args() {   # $1 = premiere file; prints: <news slot s> <specials> <promos> for prime_fill.py
  local f sp="" pr="" a nsl
  nsl=$(( $(vdur "$P" || echo 0) + $(vdur "$B" || echo 0) + $(vdur "${P2:-$P}" || echo 0) + $(vdur "$EH" || echo 0) + $(vdur "$SP" || echo 0) ))
  for f in "${FT[@]}"; do [ "$f" = "$1" ] && continue; sp+="$f=$(vdur "$f"),"; done
  for a in "$A1" "$A2" "$A3" "$EH" "$CV" "$C1" "$C2" "$C3" "$SP"; do [ -n "$a" ] && pr+="$a=$(vdur "$a"),"; done
  echo "$nsl 3 ${sp:-none=0} ${pr:-none=0}"   # news slot length, max news slots, specials, promos
}
prime_due() {   # 0 = we are in the window before 8 PM and the playlist does not yet lead into the premiere
  [ -n "$PRIME_H" ] && [ ${#FT[@]} -gt 0 ] || return 1
  local now t8; now=$(date +%s); t8=$(prime_t8); [ -n "$t8" ] || return 1
  [ "$PRIME_DONE" != "$t8" ] && [ "$now" -ge $(( t8 - PRIME_LEAD )) ] && [ "$now" -le $(( t8 - 900 )) ] && [ "$now" -ge "$PRIME_SKIP" ]
}
prime_ok_now() {   # at a slot end: rebuild here if the time to 8 PM can be filled well (else wait for the next slot end)
  local now t8 pf left; now=$(date +%s); t8=$(prime_t8); pf=$(newest_feature "${FT[@]}")
  left=$(python3 "$HOME/vijay-news-server/server/prime_fill.py" $(( t8 - now )) $(prime_args "$pf") 2>/dev/null | awk '$1=="LEFT"{print $2}')
  left=${left#-}; [ -n "$left" ] || left=9999
  if [ "$left" -le 75 ] || [ $(( t8 - now )) -lt 2700 ]; then return 0; fi
  PRIME_SKIP=$(( now + 240 )); echo "$(date '+%F %H:%M') 8 PM Special: this slot end fills to 8 PM with ${left}s off – waiting for the next one"; return 1
}
# Vijay, 6 Dec 12:26 "play the scroller saying special segment 'xyz' news at TIME": a red scroller along the top of the
# English stream (clock mode only) – the next VNN Special's title and time (IST) from feature_sched, "NOW ON" while one airs.
# Refreshed every loop (~20 s) in scroller.txt, which ffmpeg's drawtext re-reads on every frame (reload=1).
scroller_update() {
  [ -f "$HOME/.vijaynews_clock_$CH" ] || return 0
  local now L e idx f slot title tm txt kind t ni=0 ne="" nidx="" oa="" oidx="" d fnum_=${#FTCUR[@]}
  now=$(date +%s); L=$(cat "$DIR/loop_len" 2>/dev/null); L=${L%.*}; L=${L:-0}
  if [ -s "$DIR/feature_sched" ] && [ "$fnum_" -gt 0 ] && [ "$L" -gt 60 ]; then
    while read -r kind t idx; do
      f="${FTCUR[$(( idx % fnum_ ))]}"
      if [ "$kind" = P ]; then
        [ -n "${FDUR[$f]}" ] || FDUR[$f]=$(vdur "$f"); d=${FDUR[$f]:-1800}
        [ $(( now - t )) -lt "$d" ] && { oa=$t; oidx=$idx; }
      else
        if [ -z "$ne" ] || [ "$t" -lt "$ne" ]; then ne=$t; nidx=$idx; fi
      fi
    done < <(awk -v n="$now" -v L="$L" '{t=$1; while(t+L<=n) t+=L; if(t<=n){print "P",t,$2; print "F",t+L,$2} else print "F",t,$2}' "$DIR/feature_sched")
  fi
  if [ -n "$oa" ]; then idx=$oidx; kind=now; elif [ -n "$ne" ]; then idx=$nidx; kind=next; else kind=none; fi
  # Vijay, 6 Dec ~13:30: "the special segment news scroll … can run once in 5 mins for 1 min and until the programme time,
  # and next 2 hours before the programme": text only in the 2 hours before a Special starts (1 minute in every 5 – the
  # drawtext enable expression), nothing while a Special is on air (the programme has its own band). The 8 PM premiere
  # is announced first in the 2 hours before 8 PM.
  local t8 pf ptitle; t8=$(prime_t8); txt=""
  # Vijay, 6 Dec 16:22 (Kannada channel): "the scroller on the top is in English text. Also it should run only 1 hour prior
  # to the next program." Kannada channel: Kannada text, drawn as a PNG by server/scroller_png.py (ffmpeg's drawtext cannot
  # shape Kannada) and overlaid by start_stream, only in the 30 minutes before the channel's own next Special (Vijay, 14
  # Dec 20:58: "must run before the program and not more than 30 mins duration, in 30 mins run it 5-10 times" – window
  # shortened from the original 60 min); nothing while a Special is on air or when none is scheduled. The window is
  # fixed when the encoder starts (KS_*), so it is worked out from the playlist cycle: every KS_L seconds a Special
  # starts KS_NE-in-stream-time.
  if [ "$CH" != english ]; then
    KS_TXT=""; KS_NE=""; KS_L=$L
    # Vijay, 14 Dec 19:51: Agniveer Special already live but the top scroller still said "special" – kind=now (a
    # Special is airing) still has a queued "next" occurrence ne (the same loop's next airing), so the old
    # `kind != none` test passed even while on air. Must be strictly kind=next (nothing on air, nothing when none).
    if [ "$kind" = next ] && [ -n "$ne" ] && [ "$L" -gt 1900 ]; then
      f="${FTCUR[$(( idx % fnum_ ))]}"; title=$(feature_title "$f"); [ -n "$title" ] || title="ವಿಶೇಷ ವಿಶ್ಲೇಷಣೆ"
      [ -n "${FDUR[$f]}" ] || FDUR[$f]=$(vdur "$f"); KS_DUR=${FDUR[$f]%.*}; KS_DUR=${KS_DUR:-1800}
      KS_TXT="ವಿಎನ್‌ಎನ್ ವಿಶೇಷ   |   “$title”   $(kn_daypart "$ne") ಗಂಟೆಗೆ   |   ಒಂದೇ ವಿಷಯ, ಸಂಪೂರ್ಣ ವಿವರ   |   www.vnn.media      "; KS_NE=$ne
      # Vijay, 28 Dec 2026 11:47: "run a top scroller … for Bengaluru news slot also, same format same timing" – the Bengaluru News
      # slot (feature 9) gets its own line, same 30-minute window before it as every Special.
      case "$f" in feature${VN_BENGALURU_SLOT:-9}_*|feature${VN_BENGALURU_SLOT:-9}.mp4) KS_TXT="ಬೆಂಗಳೂರು ನ್ಯೂಸ್   |   ವಿಎನ್‌ಎನ್ ಕನ್ನಡ   $(kn_daypart "$ne") ಗಂಟೆಗೆ   |   ಬೆಂಗಳೂರು ಮತ್ತು ಕರ್ನಾಟಕದ ಸುದ್ದಿ   |   www.vnn.media      ";; esac
    fi
    : > "$DIR/scroller.tmp" && mv -f "$DIR/scroller.tmp" "$DIR/scroller.txt"; return 0
  elif [ "$kind" = now ]; then txt=""
  elif [ -n "$t8" ] && [ "$now" -lt "$t8" ] && [ $(( t8 - now )) -le 7200 ] && [ "$fnum_" -gt 0 ]; then
    pf=$(newest_feature "${FTCUR[@]}"); ptitle=$(feature_title "$pf"); [ -n "$ptitle" ] || ptitle="a detailed analysis"
    txt="TONIGHT AT $(TZ=Asia/Kolkata date -d "@$t8" +"%-I %p")   |   VNN SPECIAL   |   \"$ptitle\"   |   One story, all the facts, the people who matter   |   www.vnn.media"
  elif [ "$kind" = next ] && [ $(( ne - now )) -le 7200 ]; then
    f="${FTCUR[$(( idx % fnum_ ))]}"; title=$(feature_title "$f"); [ -n "$title" ] || title="a detailed analysis"
    tm=$(TZ=Asia/Kolkata date -d "@$ne" +"%-I:%M %p" 2>/dev/null)
    txt="VNN SPECIAL   |   \"$title\"   at $tm IST   |   One story, all the facts   |   www.vnn.media"
  fi
  [ -n "$txt" ] || { : > "$DIR/scroller.tmp" && mv -f "$DIR/scroller.tmp" "$DIR/scroller.txt"; return 0; }
  printf '%s      ' "$txt" > "$DIR/scroller.tmp" && mv -f "$DIR/scroller.tmp" "$DIR/scroller.txt"
}
# Vijay, 19 Dec 2026 21:22: live cricket score card, bottom right, 5 s every 60 s, both channels (clock-strip
# servers only). server/live_score.py does its own network fetch + internal throttling (a cricket-data API,
# polled every ~5 min to stay inside the free tier - NOT every call to this function) and is slow (network), so
# it always runs in the background and is skipped outright if a previous run is still going (lock file). score1/2/3.txt
# are created empty on first call so the reload=1 drawtext filters above never hit a missing file at ffmpeg start.
score_update() {
  [ -f "$HOME/.vijaynews_clock_$CH" ] || return 0
  for f in score1 score2 score3; do [ -f "$DIR/$f.txt" ] || : > "$DIR/$f.txt"; done
  local lock="$DIR/live_score.lock"
  if [ -f "$lock" ] && [ $(( $(date +%s) - $(stat -c %Y "$lock" 2>/dev/null || echo 0) )) -lt 240 ]; then return 0; fi
  : > "$lock"
  ( python3 "$HOME/vijay-news-server/server/live_score.py" "$DIR" >>"$DIR/live_score.log" 2>&1; rm -f "$lock" ) &
}
start_stream() {
  PEND_SINCE=""; FORCE_SWITCH=""
  # Playlist = one ~30-minute cycle, looped. Every news slot is wrapped in channel promos
  # (Vijay, 29 Nov 07:41: "add promos of the channel before and after each new news slot"):
  #   promo → bulletin (AI presenter opener … closer) → promo 2, repeated until ~30 min,
  # then the Earthen Hues wish card ONCE (Vijay, 29 Nov 07:15: "it should appear once in 30 min").
  : > playlist.txt; : > "$DIR/slot_ends"
  # Vijay, 29 Nov 06:15: civic sense promo (civic.mp4) "after every news segment gets over", once every CE news slots
  # (a slot ≈ 27-30 min). English: CE=2 → about once an hour (Vijay 18:22 "make it 1 hour cycle"); Kannada: CE=4 →
  # about every 2 hours. The playlist holds a multiple of CE slots, so the spacing stays even where it loops.
  # The playlist starts over whenever ANY file changes (new edition, promo, stream.sh) – on 29 Nov 19:08–20:20 that
  # happened every ~25 min, so a civic placed after slot 1 never aired. Now civic goes at the TOP of the playlist
  # (plays right after a restart) unless it aired less than ~CE slots ago; then it is pushed back by whole slots.
  # civic_next = when the civic in the current playlist is due; it counts as aired (civic_aired) only if no restart
  # came first. Without civic.mp4 nothing changes.
  local CE; case "$CH" in english) CE=${VN_CIVIC_EVERY:-2} ;; *) CE=${VN_CIVIC_EVERY:-5} ;; esac   # Kannada: 5 slots ≈ every 2h20 (Vijay 9 Dec 22:32 "not less than 2 hours frequency"; 4 slots ≈ 1h53 is under 2 h; was 3 ≈ 85 min)
  local now cvoff=0 cvmid=0 cvset=0 cvlast cvnext cvslot d; now=$(date +%s)
  local db dp dp2 cyc=0 k=0 PB PA blk=0 tot=0 ns=0 sl=0 a
  # Vijay, 1 Jan 2027 11:59 ("yes go ahead the fix"): every restart reconnects to YouTube and the first ~12 s of the first file were lost (the bulletin
  # greeting on 1 Jan 11:36, the civic video when it sat at the top). A 15 s silent VNN brand card (kannada/branding/leadin.mp4, from the repo clone)
  # now opens the playlist, so the reconnect gap eats the card and never news or civic. Kannada only; a missing file = no lead-in (as before).
  if [ "$CH" = kannada ] && [ -s "$HOME/vijay-news-server/kannada/branding/leadin.mp4" ]; then
    printf "file '%s'\n" "$HOME/vijay-news-server/kannada/branding/leadin.mp4" >> playlist.txt; tot=$((tot + 15))
  fi
  local AIS=(); for a in "$A1" "$A2" "$A3"; do [ -n "$a" ] && AIS+=("$a"); done
  # Kannada (Vijay, 9 Dec 2026: "News and one special every 1 hour"): FE defaults to 1 = news slot, then one Special (~hourly).
  # VNN Specials (Vijay, 2 Dec 2026: "one in every 2 hours"): one feature after every FE news slots (FE=3: 3 slots ≈ 88 min + the 30-min feature ≈ every 2 h),
  # taking turns 1→2→3…; the turn and the time of the last one survive playlist restarts (feature_sched → feature_aired
  # + feature_idx), so a restart neither repeats a feature early nor skips the 2-hour gap.
  # National and International News parts (science1..3): round rotation, one part after every regular bulletin. State survives restarts:
  # science_sched = start times of the parts placed in the last playlist; those already due before this restart have aired -> science_idx.
  local SCS=() sci_=0 scn_ SCX dsc=0 a_; for a_ in "$SC1" "$SC2" "$SC3"; do if [ -n "$a_" ] && [ -s "$DIR/$a_" ]; then SCS+=("$a_"); fi; done
  sci_=$(cat "$DIR/science_idx" 2>/dev/null); sci_=${sci_:-0}
  if [ -s "$DIR/science_sched" ]; then scn_=$(awk -v n="$now" '$1<=n' "$DIR/science_sched" | wc -l); sci_=$(( sci_ + scn_ )); echo "$sci_" > "$DIR/science_idx"; fi
  rm -f "$DIR/science_sched"
  if [ ${#SCS[@]} -gt 0 ]; then dsc=$(vdur "${SCS[0]}" 2>/dev/null); fi; case "$dsc" in ''|*[!0-9]*) dsc=0;; esac   # one part's length (0 = no parts)
  local FE=${VN_FEATURE_EVERY:-$([ "$CH" = kannada ] && echo 1 || echo 3)} fnum=${#FT[@]} fi_=0 flast=0 foff=0 fslot fq
  # Vijay, 9 Dec 2026: "playing the same special every 30 minutes is not good … 3-4 specials in a day in a loop, can be done when we have more
  # stories": while the Kannada stream has fewer than 4 Specials, space them out (1 Special -> every 4th news slot, 2-3 -> every 2nd) so the same
  # one is not repeated within ~2 hours; with 4+ Specials it is news, Special, news, Special.
  if [ "$CH" = kannada ] && [ -z "$VN_FEATURE_EVERY" ]; then
    if [ "$fnum" -ge 4 ]; then FE=1; elif [ "$fnum" -ge 2 ]; then FE=2; else FE=4; fi
  fi
  if [ "$fnum" -gt 0 ]; then
    # Vijay, 15 Dec 2026 11:57: "A story can run for max of 3-4 days and per day 3 times only." -> Vijay, 1 Jan 2027 23:46: "one special story can be aired only once in a day" (VN_FEATURE_PER_DAY, default 1). Vijay, 2 Jan 2027 21:05: NO daily cap - the Specials play in a continuous loop 1,2,3,4,5,6,7... (each stays 7 days, then off air to YouTube); default is now 99 = loop.
    # Kannada only: tally each Special that actually aired (elapsed in feature_sched since the last restart,
    # same check as the feature_idx advance just below) into a per-slot, per-IST-day count, used by the
    # 3x/day cap at selection time further down.
    local DCF; [ "$CH" = kannada ] && DCF="$DIR/feature_daycount_$(TZ=Asia/Kolkata date +%F)"
    if [ "$CH" = kannada ] && [ -s "$DIR/feature_sched" ]; then
      while read -r _t idx; do
        local sf sn c; sf="${FT[$(( idx % fnum ))]}"; sn=${sf#feature}; sn=${sn%%_*}
        c=$(awk -v s="$sn" '$1==s{print $2}' "$DCF" 2>/dev/null); c=${c:-0}
        { [ -s "$DCF" ] && awk -v s="$sn" '$1!=s' "$DCF"; echo "$sn $((c+1))"; } > "$DCF.tmp" 2>/dev/null && mv "$DCF.tmp" "$DCF"
      done < <(awk -v n="$now" '$1<=n{print $1,$2}' "$DIR/feature_sched")
    fi
    if [ -s "$DIR/feature_sched" ]; then   # the latest feature that was due before this restart counts as aired
      fq=$(awk -v n="$now" '$1<=n' "$DIR/feature_sched" | sort -n | tail -1)
      [ -n "$fq" ] && { echo "${fq%% *}" > "$DIR/feature_aired"; echo $(( ${fq##* } + 1 )) > "$DIR/feature_idx"; }
    fi
    rm -f "$DIR/feature_sched"
    flast=$(cat "$DIR/feature_aired" 2>/dev/null); flast=${flast:-0}
    fi_=$(cat "$DIR/feature_idx" 2>/dev/null); fi_=${fi_:-0}
    fslot=$(( db + dp + dp2 + $(vdur "$EH" || echo 0) + 60 )); [ "$fslot" -gt 300 ] || fslot=$(( 1680 + dsc ))
    local fdur; fdur=$(vdur "${FT[0]}"); fdur=${fdur:-1800}   # start-to-start gap = FE slots + one feature ≈ 2 h
    for foff in $(seq 1 "$FE"); do [ $(( now - flast + foff * fslot )) -ge $(( FE * fslot + fdur - 600 )) ] && break; done
  fi
  db=$(vdur "$B"); db=${db:-0}; dp=$(vdur "$P"); dp=${dp:-0}; dp2=$(vdur "$P2"); dp2=${dp2:-0}
  PB="$P"; PA="${P2:-$P}"                      # promo before / promo after (the same promo when there is only one)
  [ -z "$PB" ] && PB="$P2"
  # Vijay, 10 Dec 2026 12:28: "the civic sense video is too long, cut that into 3 pieces and play one at a time, themed topics, once in 1 hr".
  # civic1/2/3.mp4 (parking + footpaths | spitting, garbage, queues | conduct + national pride) take turns, one per civic slot; civic_idx
  # keeps the turn across restarts. Without the parts the full civic.mp4 plays as before.
  local CVS=() ci_ CVX CV_IN="$CV"; local CV="$CV"   # local copy: the global CV (real civic.mp4 name) must never change here (14 Dec 17:37: it still did → one more needless restart)
  for a in "$C1" "$C2" "$C3"; do [ -n "$a" ] && CVS+=("$a"); done
  # Vijay, 14 Dec 16:48 "civic sense clips get cut in between … another civic video joins": CV is overwritten below (civic1 stands
  # for "civic on"), so CUR must keep the real civic.mp4 name (CV_IN). With civic1 in CUR the main loop saw a "new" civic.mp4 on
  # every check, cleanup_old deleted and re-downloaded it, and the playlist restarted at every slot end (15:12, 16:01, 16:45…),
  # cutting the civic part that sat there.
  [ ${#CVS[@]} -gt 0 ] && CV="${CVS[0]}"
  ci_=$(cat "$DIR/civic_idx" 2>/dev/null); ci_=${ci_:-0}
  if [ -n "$CV" ]; then
    cvnext=$(cat "$DIR/civic_next" 2>/dev/null)
    # it counts as aired only if it had played ~45 s before this restart; one cut just after it began plays the SAME part again
    [ -n "$cvnext" ] && [ $(( cvnext + 45 )) -le "$now" ] && { echo "$cvnext" > "$DIR/civic_aired"; ci_=$((ci_ + 1)); echo "$ci_" > "$DIR/civic_idx"; }
    rm -f "$DIR/civic_next"
    cvlast=$(cat "$DIR/civic_aired" 2>/dev/null); cvlast=${cvlast:-0}
    cvslot=$(( db + dp + dp2 + dsc + $(vdur "$EH" || echo 0) + 35 )); [ "$cvslot" -gt 300 ] || cvslot=$(( 1620 + dsc ))
    # Kannada: one civic part per ~1 h of real time. A news slot is ~cvslot s, plus a Special (fdur / FE) when Specials alternate with the news.
    if [ "$CH" = kannada ] && [ -z "$VN_CIVIC_EVERY" ] && [ ${#CVS[@]} -gt 0 ]; then
      cet_=$(( cvslot + $([ "$fnum" -gt 0 ] && echo $(( ${fdur:-1800} / FE )) || echo 0) )); CE=$(( (3600 + cet_ / 2) / cet_ )); [ "$CE" -ge 1 ] || CE=1
    fi
    # earliest spot ≥ ~CE slots after the last civic: top of slot k (k slots in) or right after slot k's bulletin
    for k in $(seq 0 $((CE - 1))); do for m in 0 1; do
      d=$(( k * cvslot + m * (db + dp) )); cvoff=$k; cvmid=$m
      [ $(( now - cvlast + d )) -ge $(( CE * cvslot - 300 )) ] && break 2
    done; done
  fi
  # Vijay, 8 Dec 2026 09:48: "the promos should be played once in 30 mins, not earlier than that – sometimes it looks very often
  # and bores watchers". Old layout put up to five promo items around EVERY bulletin. Now ONE promo item per >=30 min (the
  # promos take turns: channel promo, Earthen Hues, AI promos, promo 2, Special teaser). Time since the last promo survives
  # restarts (promo_state: "<aired epoch> <next turn>"), so a restart never brings a promo early.
  # (Earthen Hues is not in this rotation – it has its own slot below)
  local ROT=() r_ pst_ pn_ pl_=0 pi_=0 ps=0 PROMO_GAP=${VN_PROMO_GAP:-1740} pset=0
  for r_ in "$P" "${AIS[@]}" "$P2" "$SP"; do [ -n "$r_" ] && [ -s "$DIR/$r_" ] && ROT+=("$r_"); done
  if [ -s "$DIR/promo_state" ]; then read -r pl_ pi_ < "$DIR/promo_state"; fi
  pl_=${pl_:-0}; pi_=${pi_:-0}
  pn_=$(cat "$DIR/promo_next" 2>/dev/null)
  if [ -n "$pn_" ] && [ "$pn_" -le "$now" ]; then pl_=$pn_; pi_=$((pi_ + 1)); echo "$pl_ $pi_" > "$DIR/promo_state"; fi   # it aired before this restart
  rm -f "$DIR/promo_next"
  # Vijay, 10 Dec 2026 12:26: "earthenhues promo - play the full promo only once in 2 hrs, in between just play the clip
  # 'earthenhues estate wishes VNN all the best' only". Earthen Hues gets its own slot after a bulletin, >= EH_GAP s after the last
  # one: the full promo (ehpromo.mp4) when >= EH_FULL s have passed since the last FULL one, otherwise the 8 s wish card
  # (wish.mp4). State survives restarts (eh_state: "<last EH item epoch> <last full epoch>", eh_next: "<epoch> <full|wish>").
  local EH_GAP=${VN_EH_GAP:-1740} EH_FULL=${VN_EH_FULL:-7200} ehl ehf ehk_ ehset=0 eht_
  read -r ehl ehf < "$DIR/eh_state" 2>/dev/null; ehl=${ehl:-0}; ehf=${ehf:-0}
  if [ -s "$DIR/eh_next" ]; then
    read -r eht_ ehk_ < "$DIR/eh_next"
    if [ -n "$eht_" ] && [ "$eht_" -le "$now" ]; then ehl=$eht_; [ "$ehk_" = full ] && ehf=$eht_; echo "$ehl $ehf" > "$DIR/eh_state"; fi   # it aired before this restart
  fi
  rm -f "$DIR/eh_next"
  ps=$(( now - pl_ )); [ "$ps" -gt 100000 ] && ps=100000
  # Vijay, 29 Dec 2026 18:45: VNN support promo (supportpromo.mp4) on both channels once in 3 hrs. It takes that news slot's one
  # promo place (no other promo beside it). State survives restarts: sup_state = last airing, sup_next = due in this playlist.
  local SUP_GAP=${VN_SUPPORT_GAP:-9900} supl supn_ supset=0   # 2h45: it lands on the first news-slot end after that, i.e. about every 3 h
  supl=$(cat "$DIR/sup_state" 2>/dev/null); supl=${supl:-0}
  supn_=$(cat "$DIR/sup_next" 2>/dev/null)
  if [ -n "$supn_" ] && [ "$supn_" -le "$now" ]; then supl=$supn_; echo "$supl" > "$DIR/sup_state"; fi
  rm -f "$DIR/sup_next"
  # 8 PM premiere lead-in (see prime_t8 above): fill the time to 8 PM, then the newest Special, then the usual loop
  local t8_ pf_ l_ it_ nm_ pidx_ pnews_ j_
  t8_=$(prime_t8)
  if [ -n "$t8_" ] && [ "$fnum" -gt 0 ] && [ -n "$B" ] && [ $(( t8_ - now )) -gt 120 ] && [ $(( t8_ - now )) -le "$PRIME_LEAD" ]; then
    pf_=$(newest_feature "${FT[@]}"); l_=""
    [ -n "$pf_" ] && l_=$(python3 "$HOME/vijay-news-server/server/prime_fill.py" $(( t8_ - now )) $(prime_args "$pf_") 2>/dev/null)
    if [ -n "$pf_" ] && printf '%s\n' "$l_" | grep -q '^LEFT'; then   # no plan (python3 missing…) → no lead-in, normal loop
      while read -r it_ nm_; do
        case "$it_" in
          NEWS) for j_ in "$PB" "$B" "$PA" "${WC:-$EH}" "$SP"; do [ -n "$j_" ] && { printf "file '%s'\n" "$DIR/$j_" >> playlist.txt; tot=$((tot + $(vdur "$j_"))); }; done
                wc -l < playlist.txt >> "$DIR/slot_ends" ;;   # (not counted in ns: the loop's civic/Special/promo spacing stays as before)
          SPECIAL|PROMO) [ -s "$DIR/$nm_" ] && { printf "file '%s'\n" "$DIR/$nm_" >> playlist.txt; tot=$((tot + $(vdur "$nm_"))); } ;;
        esac
      done < <(printf '%s\n' "$l_" | grep -v '^LEFT')
      for j_ in "${!FT[@]}"; do [ "${FT[$j_]}" = "$pf_" ] && pidx_=$j_; done
      echo "$(( now + tot )) ${pidx_:-0}" >> "$DIR/feature_sched"
      printf "file '%s'\n" "$DIR/$pf_" >> playlist.txt; tot=$((tot + $(vdur "$pf_"))); wc -l < playlist.txt >> "$DIR/slot_ends"
      echo "$t8_" > "$DIR/feature_aired"; flast=$t8_; PRIME_DONE=$t8_
      for foff in $(seq 1 "$FE"); do [ $(( now + tot - flast + foff * fslot )) -ge $(( FE * fslot + fdur - 600 )) ] && break; done
      echo "$(date '+%F %H:%M') 8 PM VNN Special: $pf_ ($(feature_title "$pf_")) starts at $(TZ=Asia/Kolkata date -d "@$(( now + tot - $(vdur "$pf_") ))" +%H:%M:%S) IST after $(( $(wc -l < playlist.txt) - 1 )) lead-in items"
    fi
  fi
  while :; do
    cyc=0; k=0
    if [ -n "$B" ] && [ "$db" -gt 0 ]; then
      while :; do
        if [ -n "$CV" ] && [ $cvmid -eq 0 ] && [ $(( (ns + CE - cvoff) % CE )) -eq 0 ]; then
          [ $cvset -eq 0 ] && { echo $(( now + tot + cyc )) > "$DIR/civic_next"; cvset=1; }
          if [ ${#CVS[@]} -gt 0 ]; then CVX="${CVS[$(( ci_ % ${#CVS[@]} ))]}"; ci_=$((ci_ + 1)); else CVX="$CV"; fi
          printf "file '%s'\n" "$DIR/$CVX" >> playlist.txt; cyc=$((cyc + $(vdur "$CVX")))
        fi
        # Vijay, 31 Dec 2026 23:35: animated New Year 2027 card (nycard.mp4) before every news slot until 1 Jan 18:00 IST. It is only on air
        # while the asset is on the release (the scheduled 18:00 task removes it), so the file's presence is the switch.
        [ -n "$NYC" ] && [ -s "$DIR/$NYC" ] && { printf "file '%s'\n" "$DIR/$NYC" >> playlist.txt; cyc=$((cyc + $(vdur "$NYC"))); }
        printf "file '%s'\n" "$DIR/$B" >> playlist.txt; cyc=$((cyc + db)); ps=$((ps + db))
        if [ ${#SCS[@]} -gt 0 ]; then   # National and International News part (round rotation) after every regular bulletin
          SCX="${SCS[$(( sci_ % ${#SCS[@]} ))]}"; echo "$(( now + tot + cyc ))" >> "$DIR/science_sched"
          printf "file '%s'\n" "$DIR/$SCX" >> playlist.txt; a_=$(vdur "$SCX"); a_=${a_:-0}; cyc=$((cyc + a_)); ps=$((ps + a_)); sci_=$((sci_ + 1))
        fi
        if [ -n "$CV" ] && [ $cvmid -eq 1 ] && [ $(( (ns + CE - cvoff) % CE )) -eq 0 ]; then
          [ $cvset -eq 0 ] && { echo $(( now + tot + cyc )) > "$DIR/civic_next"; cvset=1; }
          if [ ${#CVS[@]} -gt 0 ]; then CVX="${CVS[$(( ci_ % ${#CVS[@]} ))]}"; ci_=$((ci_ + 1)); else CVX="$CV"; fi
          printf "file '%s'\n" "$DIR/$CVX" >> playlist.txt; cyc=$((cyc + $(vdur "$CVX")))
        fi
        ns=$((ns + 1))
        # Vijay, 29 Dec 2026 14:11/14:45/15:05 ("yes"): BENGALURU NEWS plays after EVERY regular bulletin (incl. its National and International part) as a
        # separate segment: its own promo, then the segment (the INTRO is baked into the start of feature9), then the INTRO again (bnintro.mp4).
        # Only the other promos stay apart: never a promo right next to this promo (they follow the segment, never precede it).
        local bnf_="" bnj_ bnseg_=0 promo_in_slot_=0
        if [ "$CH" = kannada ] && [ "${VN_BENGALURU_SLOT:-9}" != 0 ]; then
          for bnj_ in "${!FT[@]}"; do case "${FT[$bnj_]}" in feature${VN_BENGALURU_SLOT:-9}_*|feature${VN_BENGALURU_SLOT:-9}.mp4) bnf_="${FT[$bnj_]}"; break;; esac; done
          if [ -n "$bnf_" ]; then
            [ -n "$BNP" ] && [ -s "$DIR/$BNP" ] && { printf "file '%s'\n" "$DIR/$BNP" >> playlist.txt; cyc=$((cyc + $(vdur "$BNP"))); ps=$((ps + $(vdur "$BNP"))); }
            echo "$(( now + tot + cyc )) $bnj_" >> "$DIR/feature_sched"
            printf "file '%s'\n" "$DIR/$bnf_" >> playlist.txt; cyc=$((cyc + $(vdur "$bnf_"))); ps=$((ps + $(vdur "$bnf_")))
            [ -n "$BNI" ] && [ -s "$DIR/$BNI" ] && { printf "file '%s'\n" "$DIR/$BNI" >> playlist.txt; cyc=$((cyc + $(vdur "$BNI"))); ps=$((ps + $(vdur "$BNI"))); }
            bnseg_=1
          fi
        fi
        # ONE promo item, only when >= PROMO_GAP s of programme have aired since the last one (see the note above)
        if [ -n "$SUPP" ] && [ -s "$DIR/$SUPP" ] && [ $(( now + tot + cyc - supl )) -ge "$SUP_GAP" ]; then
          supl=$(( now + tot + cyc )); [ $supset -eq 0 ] && { echo "$supl" > "$DIR/sup_next"; supset=1; }
          printf "file '%s'\n" "$DIR/$SUPP" >> playlist.txt; cyc=$((cyc + $(vdur "$SUPP"))); ps=0; promo_in_slot_=1
        fi
        if [ ${#ROT[@]} -gt 0 ] && [ "$ps" -ge "$PROMO_GAP" ]; then
          a="${ROT[$(( pi_ % ${#ROT[@]} ))]}"
          [ $pset -eq 0 ] && { echo $(( now + tot + cyc )) > "$DIR/promo_next"; pset=1; }
          printf "file '%s'\n" "$DIR/$a" >> playlist.txt; cyc=$((cyc + $(vdur "$a"))); pi_=$((pi_ + 1)); ps=0; promo_in_slot_=1
        fi
        # (27 Dec 14:58 once-per-55-min Bengaluru promo window removed 29 Dec 15:05: the promo now leads every Bengaluru segment, see above)
        if [ -n "$EH$WC" ] && [ "$promo_in_slot_" -eq 0 ] && [ $(( now + tot + cyc - ehl )) -ge "$EH_GAP" ]; then   # Earthen Hues slot: full promo once per EH_FULL, else the wish card
          eht_=$(( now + tot + cyc ))
          if [ -n "$EH" ] && { [ -z "$WC" ] || [ $(( eht_ - ehf )) -ge "$EH_FULL" ]; }; then a="$EH"; ehk_=full; ehf=$eht_; else a="$WC"; ehk_=wish; fi
          [ $ehset -eq 0 ] && { echo "$eht_ $ehk_" > "$DIR/eh_next"; ehset=1; }
          printf "file '%s'\n" "$DIR/$a" >> playlist.txt; cyc=$((cyc + $(vdur "$a"))); ehl=$eht_
        fi
        if [ "$fnum" -gt 0 ] && [ $(( (ns - foff) % FE )) -eq 0 ] && [ "$ns" -ge "$foff" ]; then
          if [ "$CH" = kannada ]; then
            # Vijay, 15 Dec 2026: max 3 airings/day per Special. Walk forward from fi_ for a slot still under
            # today's cap; if every active Special has already hit 3 today, skip the Special this slot (news only).
            local try=0 cand csn cc chosen=""
            # Vijay, 27 Dec 2026 14:05: BENGALURU NEWS (Special slot 9) "should be aired once in 2-3 hrs": it takes the first Special
            # opportunity in every window and is exempt from the 3-a-day cap; the other Specials rotate as before.
            # Vijay, 28 Dec 2026 00:10: "run like regular news once after the regular news in a separate segment", every 2 hours:
            # the Special slot sits right after a news slot (bulletin + promos), so it airs straight after the regular news;
            # window = VN_BENGALURU_WINDOW seconds (default 7200 = 2 h; was 9000).
            # (29 Dec 15:05: Bengaluru News now plays after every regular bulletin, see above; the rotation below skips its slot)
            while [ "$try" -lt "$fnum" ]; do
              cand="${FT[$(( (fi_ + try) % fnum ))]}"; csn=${cand#feature}; csn=${csn%%_*}
              if [ "$bnseg_" -eq 1 ] && [ "$csn" = "${VN_BENGALURU_SLOT:-9}" ]; then try=$((try + 1)); continue; fi
              cc=$(awk -v s="$csn" '$1==s{print $2}' "$DCF" 2>/dev/null); cc=${cc:-0}
              if [ "$cc" -lt "${VN_FEATURE_PER_DAY:-99}" ]; then chosen="$cand"; fi_=$(( fi_ + try + 1 )); break; fi
              try=$((try + 1))
            done
            if [ -n "$chosen" ]; then
              a="$chosen"; echo "$(( now + tot + cyc )) $(( fi_ - 1 ))" >> "$DIR/feature_sched"
              printf "file '%s'\n" "$DIR/$a" >> playlist.txt; cyc=$((cyc + $(vdur "$a"))); ps=$((ps + $(vdur "$a")))
            fi
          else
            a="${FT[$(( fi_ % fnum ))]}"; echo "$(( now + tot + cyc )) $fi_" >> "$DIR/feature_sched"; fi_=$((fi_ + 1))
            printf "file '%s'\n" "$DIR/$a" >> playlist.txt; cyc=$((cyc + $(vdur "$a"))); ps=$((ps + $(vdur "$a")))
          fi
        fi
        wc -l < playlist.txt >> "$DIR/slot_ends"     # a news slot (incl. its promos / Special) ends here
        k=$((k + 1))
        if [ -n "$CV" ]; then [ $((ns % CE)) -eq 0 ] && break     # with civic.mp4 a block = CE news slots
        else [ $cyc -ge 1680 ] || [ $k -ge 12 ] && break; fi
      done
    else
      [ -n "$P" ] && { printf "file '%s'\n" "$DIR/$P" >> playlist.txt; cyc=$((cyc + dp)); }
    fi
    [ -n "$WC" ] && [ -z "$EH" ] && printf "file '%s'\n" "$DIR/$WC" >> playlist.txt   # the full promo replaces the short wish clip
    tot=$((tot + cyc)); blk=$((blk + 1))
    # keep adding blocks until every AI promo has had its turn (the playlist loops, so 1→2→3 must all be in it)
    # keep going until the loop point is clean: every AI promo has had its turn AND (with civic.mp4) the number of
    # news slots is a multiple of CE, so the civic spacing also holds where the playlist wraps (max 16 blocks)
    if [ $blk -lt 16 ] && [ $cyc -gt 0 ]; then
      [ ${#AIS[@]} -gt 0 ] && [ $((sl % ${#AIS[@]})) -ne 0 ] && continue
      [ -n "$CV" ] && [ $((ns % CE)) -ne 0 ] && continue
      # with features: the playlist holds at least one, and ends where the wrap keeps the FE-slot gap (ns a multiple of FE)
      [ "$fnum" -gt 0 ] && { [ "$ns" -lt "$foff" ] || [ $((ns % FE)) -ne 0 ]; } && continue
    fi
    break
  done
  slot_bounds_calc; FTCUR=("${FT[@]}"); scroller_update; score_update
  CUR="$B|$P|$P2|$WC|$CV_IN|$C1|$C2|$C3|$A1|$A2|$A3|$EH|$SP|$BNP|$BNI|$SUPP|$NYC|$SC1|$SC2|$SC3|${FT[*]}"; : > "$PROG"
  echo "$(date '+%F %H:%M') LIVE ($CH): $B + $P + $P2 + $WC + $CV_IN + civic parts: $C1 $C2 $C3 + AI promos: $A1 $A2 $A3 + Earthen Hues: $EH + VNN Specials (every $FE slots, first after slot $foff): ${FT[*]} (cycle ~$((tot/60)) min, $blk blocks)"
  if [ -f "$HOME/.vijaynews_clock_$CH" ]; then
    # Vijay, 29 Nov: LIVE | date | ticking time IST, drawn live over the strip (like the Kannada Mac).
    # Needs a server that can re-encode 1080p25 (Oracle Always Free Ampere A1) – enabled by that file.
    local F="$HOME/vijay-news-server/english/fonts/inter-latin-800-normal.ttf"
    local VF="drawtext=fontfile=$F:text='LIVE':fontsize=22:fontcolor=white:box=1:boxcolor=0xE11D2E@1.0:boxborderw=8|15:x=24:y=h-33,"
    VF+="drawtext=fontfile=$F:text='%{localtime\:%d-%m-%Y}  |  %{localtime\:%A}  |  %{localtime\:%I}\:%{localtime\:%M} %{localtime\:%p} IST  |  www.vnn.media':fontsize=22:fontcolor=white:box=1:boxcolor=0x0B1A3A@1.0:boxborderw=8|14:x=99:y=h-33"
    # Live cricket score card (Vijay, 19 Dec 2026 21:22: "once in 1 min for 5 sec showing the scores, batters
    # score, bowlers wickets", bottom right). Populated by server/live_score.py (called from the main loop below,
    # ~every 5 min) into score1/2/3.txt in $DIR; reload=1 re-reads each frame, same trick as scroller.txt. Empty
    # files (no live match) draw as an ~empty box = effectively invisible. Never blocks the stream if the files
    # are missing or the fetch fails - score_init (below) always creates them first.
    VF+=",drawtext=fontfile=$F:textfile=$DIR/score1.txt:reload=1:expansion=none:fontsize=24:fontcolor=white:box=1:boxcolor=0x0B1A3A@0.92:boxborderw=8|12:x=w-tw-24:y=h-182:enable='lt(mod(t\\,60)\\,5)'"
    VF+=",drawtext=fontfile=$F:textfile=$DIR/score2.txt:reload=1:expansion=none:fontsize=22:fontcolor=white:box=1:boxcolor=0x0B1A3A@0.92:boxborderw=8|10:x=w-tw-24:y=h-136:enable='lt(mod(t\\,60)\\,5)'"
    VF+=",drawtext=fontfile=$F:textfile=$DIR/score3.txt:reload=1:expansion=none:fontsize=22:fontcolor=white:box=1:boxcolor=0x0B1A3A@0.92:boxborderw=8|10:x=w-tw-24:y=h-92:enable='lt(mod(t\\,60)\\,5)'"
    # Smooth scroll (6 Dec QC): x from the frame number = a constant 6 px every frame (x from time moved 6,6,4,6 px = judder
    # that looks blurry); 1 minute in every 5 = 1500 of every 7500 frames; expansion=none so a "%" in a title cannot break it.
    local SC_X="x=W-mod(mod(n\\,7500)*6\\,W+w):y=0"
    if [ "$CH" = kannada ]; then
      # Kannada: the scroller is a PNG overlay (Kannada text drawn by server/scroller_png.py; drawtext cannot shape Kannada),
      # visible only in the 30 minutes before the next Kannada Special (Vijay, 14 Dec 20:58: window shortened from 60 to
      # 30 min; "in 30 mins run it 5-10 times" – the existing 1-minute-in-every-5 duty cycle already gives 6 occurrences
      # in a 30-min window, so that part is unchanged). Window computed from the playlist cycle KS_L and the next
      # Special's start KS_NE. No Special scheduled, or any problem making the PNG → no scroller.
      local SCPNG="$DIR/scroller_kn.png" SCE
      KS_END_ACT=""   # when the Special shown in the strip has finished: the strip then restarts (see the main loop)
      KS_START_ACT=""  # when the Special shown in the strip actually starts airing: the strip restarts THEN too (see the main loop)
      if [ -n "$KS_TXT" ] && [ -n "$KS_NE" ] && python3 "$HOME/vijay-news-server/server/scroller_png.py" "$SCPNG" "$KS_TXT" >/dev/null 2>&1 && [ -s "$SCPNG" ]; then
        KS_START_ACT=$KS_NE
        KS_END_ACT=$(( KS_NE + ${KS_DUR:-1800} + 60 ))
        SCE=$(( 1800 + KS_L - ( (KS_NE - $(date +%s)) % KS_L ) ))   # window: stream time t with (t+SCE) mod KS_L < 1800
        echo "$(date '+%F %H:%M') Kannada top scroller: Special at $(TZ=Asia/Kolkata date -d "@$KS_NE" +%H:%M) IST, shown 30 min before it (every $KS_L s)"
        TZ=Asia/Kolkata ffmpeg -hide_banner -loglevel error -re -stream_loop -1 -f concat -safe 0 -i playlist.txt -loop 1 -framerate 25 -i "$SCPNG" \
          -filter_complex "[0:v]${VF}[b];[b][1:v]overlay=${SC_X}:enable='lt(mod(n\\,7500)\\,1500)*lt(mod(t+${SCE}\\,${KS_L})\\,1800)':eof_action=repeat:format=auto[o]" \
          -map "[o]" -map 0:a:0? -c:v libx264 -preset veryfast -b:v $VB -minrate $VB -maxrate $VB -bufsize $VBB -x264-params nal-hrd=cbr \
          -g 50 -keyint_min 50 -r 25 -pix_fmt yuv420p -c:a copy -progress "$PROG" -stats_period 5 "${OUT[@]}" &
      else
        TZ=Asia/Kolkata ffmpeg -hide_banner -loglevel error -re -stream_loop -1 -f concat -safe 0 -i playlist.txt \
          -vf "$VF" -c:v libx264 -preset veryfast -b:v $VB -minrate $VB -maxrate $VB -bufsize $VBB -x264-params nal-hrd=cbr \
          -g 50 -keyint_min 50 -r 25 -pix_fmt yuv420p -c:a copy -progress "$PROG" -stats_period 5 "${OUT[@]}" &
      fi
    else
      VF+=",drawtext=fontfile=$F:textfile=$DIR/scroller.txt:reload=1:expansion=none:fontsize=26:fontcolor=white:box=1:boxcolor=0xE11D2E@0.95:boxborderw=8|12:"
      VF+="x=w-mod(mod(n\\,7500)*6\\,w+tw):y=6:enable='lt(mod(n\\,7500)\\,1500)'"
      if gl_on; then
        if gl_enc_alive; then   # encoder already on air: only the feeder is replaced – no reconnect, no blip
          gl_feeder; echo "$(date '+%F %H:%M') gapless: feeder replaced, encoder stays connected" >&2
        else
          [ -p "$GL_FIFO" ] || { rm -f "$GL_FIFO"; mkfifo "$GL_FIFO"; }
          exec 9<>"$GL_FIFO"; GL_T0=$(date +%s.%N)
          TZ=Asia/Kolkata ffmpeg -hide_banner -loglevel error -fflags +genpts+discardcorrupt -probesize 10M -analyzeduration 5M -f mpegts -i "$GL_FIFO" \
            -vf "$VF" -c:v libx264 -preset veryfast -b:v $VB -minrate $VB -maxrate $VB -bufsize $VBB -x264-params nal-hrd=cbr \
            -g 50 -keyint_min 50 -r 25 -pix_fmt yuv420p -c:a aac -b:a 192k "${OUT[@]}" 9<&- &
          GL_ENC=$!; STARTED=$(date +%s); gl_feeder; echo "$(date '+%F %H:%M') gapless encoder started" >&2
        fi
      else
      TZ=Asia/Kolkata ffmpeg -hide_banner -loglevel error -re -stream_loop -1 -f concat -safe 0 -i playlist.txt \
        -vf "$VF" -c:v libx264 -preset veryfast -b:v $VB -minrate $VB -maxrate $VB -bufsize $VBB -x264-params nal-hrd=cbr \
        -g 50 -keyint_min 50 -r 25 -pix_fmt yuv420p -c:a copy -progress "$PROG" -stats_period 5 "${OUT[@]}" &
      fi
    fi
  else
  ffmpeg -hide_banner -loglevel error -re -stream_loop -1 -f concat -safe 0 -i playlist.txt -c copy \
    -progress "$PROG" -stats_period 5 "${OUT[@]}" &
  fi
  if gl_on && [ -n "$GL_ENC" ]; then PID=$GL_ENC; else PID=$!; STARTED=$(date +%s); fi
}
# Vijay, 9 Dec 2026 09:57 (frozen frame before the promo greeting at the 09:11 "new video – switching" restart): the old encoder
# used to get a fixed 2 s + 1 s pause before the new one started (YouTube froze on the last frame for 4-5 s). Now stop waits only
# until ffmpeg has really exited (polled every 0.1 s, kill -9 after 2 s) and the new encoder starts at once.
# GAPLESS switching (Vijay, 18 Dec 2026 18:07: "YouTube is not receiving enough video" at every programme switch). Opt-in per channel
# with the file ~/.vijaynews_gapless_<channel> (English only; Kannada keeps its own scroller logic). One ENCODER (drawtext strip + scroller ->
# YouTube) stays connected for hours; a cheap copy-only FEEDER plays playlist.txt into a named pipe. At a programme switch only the feeder
# is replaced (timestamps continue via -output_ts_offset), so YouTube never sees the connection drop. Delete the file to go back.
GL_FIFO="$DIR/feed.ts"; GL_ENC=""; FPID=""; GL_T0=0
gl_on() { [ "$CH" != kannada ] && [ -f "$HOME/.vijaynews_gapless_$CH" ] && [ -f "$HOME/.vijaynews_clock_$CH" ]; }
gl_enc_alive() { [ -n "$GL_ENC" ] && kill -0 "$GL_ENC" 2>/dev/null; }
gl_feeder() {   # copy-only player of playlist.txt into the pipe, timestamps continuing from the encoder's start
  local off; off=$(awk -v n="$(date +%s.%N)" -v t="$GL_T0" 'BEGIN{o=n-t; if(o<0)o=0; printf "%.3f", o}')
  ffmpeg -hide_banner -loglevel error -re -stream_loop -1 -f concat -safe 0 -i playlist.txt -c copy -output_ts_offset "$off" \
    -progress "$PROG" -stats_period 5 -f mpegts pipe:1 > "$GL_FIFO" 2>> "$DIR/feeder.err" &
  FPID=$!
}
gl_stop_feeder() { [ -n "$FPID" ] && kill "$FPID" 2>/dev/null; [ -n "$FPID" ] && wait "$FPID" 2>/dev/null; FPID=""; }
stop_stream() { gl_stop_feeder; [ -n "$PID" ] && kill "$PID" 2>/dev/null; local i_=0; while [ -n "$PID" ] && kill -0 "$PID" 2>/dev/null && [ $i_ -lt 20 ]; do sleep 0.1; i_=$((i_+1)); done; [ -n "$PID" ] && kill -9 "$PID" 2>/dev/null; wait "$PID" 2>/dev/null; PID=""; GL_ENC=""; exec 9>&- 2>/dev/null; }
stop_for_switch() { if gl_on && gl_enc_alive; then gl_stop_feeder; else stop_stream; sleep 0.3; fi; }   # gapless: only the feeder changes
cleanup_old() {   # keep only the files in use (saves disk on the 47 GB free server)
  for f in bulletin_*.mp4 promo_*.mp4 promo2_*.mp4 wish_*.mp4 civic_*.mp4 civic[123]_*.mp4 aipromo[123]_*.mp4 ehpromo_*.mp4 specialpromo_*.mp4 bnpromo_*.mp4 bnintro_*.mp4 supportpromo_*.mp4 nycard_*.mp4 science[123]_*.mp4 feature[0-9]*_*.mp4; do [ -e "$f" ] || continue; [ "$f" = "$HELD" ] && continue; case "$CUR" in *"$f"*) ;; *) rm -f "$f";; esac; done
}
# wd_slow: 0 = the output has advanced < 50 % of real time over the last 90+ s (hung/starved connection). Baseline resets on any restart
# (out_time goes backwards) so a programme switch or a new feeder never counts.
wd_slow() {
  local ot now adv
  ot=$(grep -a '^out_time_us=' "$PROG" 2>/dev/null | tail -1 | cut -d= -f2); [[ "$ot" =~ ^[0-9]+$ ]] || return 1
  now=$(date +%s)
  if [ -z "$WD_T0" ] || [ "$ot" -lt "${WD_OT0:-0}" ]; then WD_T0=$now; WD_OT0=$ot; return 1; fi
  [ $(( now - WD_T0 )) -ge "${WD_SLOW_SECS:-90}" ] || return 1
  adv=$(( (ot - WD_OT0) / 1000000 )); local el=$(( now - WD_T0 )); WD_T0=$now; WD_OT0=$ot
  [ "$adv" -lt $(( el / 2 )) ]
}
trap 'stop_stream; exit 0' INT TERM
echo "=== Vijay News $CH stream server $(date '+%F %H:%M') ==="
SELF_COPY="$HOME/vn-stream/.stream_sh_running_$CH"; cp "$0" "$SELF_COPY" 2>/dev/null; U=0
# Vijay, 29 Nov: "live stream affected, fix it properly so that it should not break in future" – a 3-minute
# download before going live made YouTube end the broadcast. Now: go live at once with the files already here,
# then look for new ones while streaming.
B=$(ls -t bulletin_*.mp4 2>/dev/null | head -1); P=$(ls -t promo_*.mp4 2>/dev/null | head -1); P2=$(ls -t promo2_*.mp4 2>/dev/null | head -1); WC=$(ls -t wish_*.mp4 2>/dev/null | head -1); CV=$(ls -t civic_*.mp4 2>/dev/null | head -1); C1=$(ls -t civic1_*.mp4 2>/dev/null | head -1); C2=$(ls -t civic2_*.mp4 2>/dev/null | head -1); C3=$(ls -t civic3_*.mp4 2>/dev/null | head -1)
A1=$(ls -t aipromo1_*.mp4 2>/dev/null | head -1); A2=$(ls -t aipromo2_*.mp4 2>/dev/null | head -1); A3=$(ls -t aipromo3_*.mp4 2>/dev/null | head -1)
EH=$(ls -t ehpromo_*.mp4 2>/dev/null | head -1); SP=$(ls -t specialpromo_*.mp4 2>/dev/null | head -1); BNP=$(ls -t bnpromo_*.mp4 2>/dev/null | head -1); BNI=$(ls -t bnintro_*.mp4 2>/dev/null | head -1); SUPP=$(ls -t supportpromo_*.mp4 2>/dev/null | head -1); NYC=$(ls -t nycard_*.mp4 2>/dev/null | head -1); SC1=""; SC2=""; SC3=""   # set by refresh() only while fresh
FT=(); for n_ in $(seq 1 14); do f_=$(ls -t feature${n_}_*.mp4 2>/dev/null | head -1); [ -n "$f_" ] && FT+=("$f_"); done
T=0
if [ -n "$B$P" ]; then sleep 2; start_stream; T=1; fi
while true; do
  if [ -n "$HOLD_UNTIL" ] && [[ ! "$(date +%F)" < "$HOLD_UNTIL" ]]; then echo "$(date '+%F %H:%M') new date $HOLD_UNTIL – midnight edition on air"; T=0; FORCE_SWITCH=1; fi
  if [ $T -le 0 ]; then refresh; T=9; U=$((U+1)); fi     # check GitHub every ~3 minutes (well inside the free API limit)
  # Self-update (Vijay, 29 Nov: no Oracle sign-in needed for changes): every ~30 min pull the repo; if this
  # script changed, exit – systemd restarts it within 3 s and it goes live again at once with the local files.
  if [ "${U:-0}" -ge 10 ]; then U=0
    if { git -C "$HOME/vijay-news-server" pull -q --ff-only origin main 2>/dev/null || { git -C "$HOME/vijay-news-server" fetch -q origin main 2>/dev/null && git -C "$HOME/vijay-news-server" reset -q --hard origin/main 2>/dev/null; }; } && ! cmp -s "$0" "$SELF_COPY"; then RELOAD=1; fi
  fi
  if [ -n "$RELOAD" ] && boundary_wait; then echo "$(date '+%F %H:%M') stream.sh updated – reloading"; stop_stream; exit 0; fi
  T=$((T-1))
  # no bulletin yet → stream the promo alone (it is replaced by bulletin + promo as soon as a bulletin is published)
  if [ -z "$B" ] && [ -z "$P" ]; then echo "$(date '+%F %H:%M') waiting for the first video from GitHub…"; sleep 60; T=0; continue; fi
  if [ "$(ingest_now)" != "$ING" ] && [ -n "$PID" ]; then
    ING=$(ingest_now); set_out; echo "$(date '+%F %H:%M') YouTube ingest → $ING"; stop_stream; sleep 0.3; start_stream
  fi
  if gl_on && gl_enc_alive && [ -n "$FPID" ] && ! kill -0 "$FPID" 2>/dev/null; then echo "$(date '+%F %H:%M') gapless: feeder ended – restarting the feeder only"; gl_feeder; fi
  if [ -z "$PID" ] || ! kill -0 "$PID" 2>/dev/null; then
    [ -n "$PID" ] && { if [ "$CH" = english ]; then echo "$(date '+%F %H:%M') stream dropped – FULL service restart (180 s quiet, then systemd starts a fresh process; 22 Dec 20:42 a 45 s in-process restart left YouTube stuck for 12 h)"; PID=""; sleep ${VN_YT_RECONNECT_GAP:-180}; exit 0; fi; echo "$(date '+%F %H:%M') stream dropped – restarting in ${VN_DROP_GAP:-45} s (a shorter gap left YouTube stuck on Preparing stream, 18 Dec)"; sleep ${VN_DROP_GAP:-45}; }
    ING=$(ingest_now); set_out
    start_stream; cleanup_old
  elif [ "$B|$P|$P2|$WC|$CV|$C1|$C2|$C3|$A1|$A2|$A3|$EH|$SP|$BNP|$BNI|$SUPP|$NYC|$SC1|$SC2|$SC3|${FT[*]}" != "$CUR" ] && boundary_wait; then
    echo "$(date '+%F %H:%M') new video – switching"; stop_for_switch; start_stream; cleanup_old
  elif [ "$CH" = kannada ] && [ "${VN_BENGALURU_SLOT:-9}" != 0 ] && [ -n "$BN_WIN" ] && [ $(( $(date +%s) / ${VN_BENGALURU_WINDOW:-7200} )) -gt "$BN_WIN" ] && boundary_wait; then
    # Vijay, 28 Dec 2026 11:46: Bengaluru News had not aired since 06:24. The playlist loops unchanged until a video file changes, so
    # the once-per-window Bengaluru rule was only evaluated at a rebuild. A new window has begun: rebuild at a slot end so it is
    # evaluated again and the Special goes in after the next news slot.
    echo "$(date '+%F %H:%M') new Bengaluru News window – rebuilding the playlist"; stop_for_switch; start_stream; cleanup_old
  elif [ "$CH" = kannada ] && [ -n "$KS_START_ACT" ] && [ "$(date +%s)" -ge "$KS_START_ACT" ]; then
    # Vijay, 15 Dec 22:00: the scroller was still announcing "at 7:47 PM" WHILE that very Special was airing. The PNG
    # text and its show/hide window are both baked into the ffmpeg filter once at encoder start and then repeat on a
    # fixed period for as long as this encoder keeps running – they do not know the special has actually started, so a
    # stale pre-show banner can resurface on a later playlist cycle even during the special's own airtime. Restart the
    # instant the announced start time arrives (no boundary_wait, same reasoning as the end-time fix below): the fresh
    # encoder recomputes kind=now → no scroller text at all → nothing stale can show during the airing.
    # Vijay, 29 Dec 2026 13:57: this restart rebuilt the playlist from the top (bulletin intro + promos) at the very moment the Special was
    # due, so the Special (Bengaluru News) never aired (13:48 today). NEVER restart at a Special's start: log it once and keep playing.
    # The pre-show scroller may stay visible during the airing; that is cosmetic, a cut Special is an on-air miss.
    echo "$(date '+%F %H:%M') Kannada Special starting now – NOT restarting (the Special must play); scroller may linger"; KS_START_ACT=""
  elif [ "$CH" = kannada ] && [ -n "$KS_END_ACT" ] && [ "$(date +%s)" -gt "$KS_END_ACT" ]; then
    # Vijay, 9 Dec 22:16: the Special was over but the top scroller still said "8:23 PM" – the strip's text and window are fixed
    # when the encoder starts and repeat every playlist cycle. Once the Special it announces has finished, rebuild (new time).
    # Vijay, 15 Dec 07:47: this still lingered after the telecast because it waited for boundary_wait (a slot end, up to
    # ~90 min away) before correcting itself. A stale/wrong scroller is itself an on-air error, so this one switches at
    # once (no boundary_wait) – accepting one more short reconnect blip right after each Special ends, in exchange for
    # never showing an already-aired Special's old time again.
    echo "$(date '+%F %H:%M') Kannada Special finished – refreshing the top scroller time now"; stop_stream; sleep 0.3; start_stream; cleanup_old
  elif prime_due && boundary_wait && prime_ok_now; then
    echo "$(date '+%F %H:%M') 8 PM VNN Special – rebuilding the playlist so the premiere starts at 8 PM"; stop_stream; sleep 0.3; start_stream; cleanup_old
  elif [ "$ING" = backup ] && [ $(( $(date +%s) - ${STARTED:-0} )) -gt ${VN_BACKUP_YIELD:-900} ]; then
    # Vijay, 1 Dec: YouTube stays on the BACKUP ingest after any blip of the primary (the Mac with the clock strip, e.g.
    # when it switches to a new edition) and never moves back by itself. Every 15 min the backup reconnects (~3 s):
    # if the Mac is sending, YouTube returns to it (strip back); if not, the backup carries on after a short blip.
    echo "$(date '+%F %H:%M') backup: periodic reconnect so YouTube can return to the primary"; stop_stream; sleep 0.3; start_stream
  elif [ -s "$FBFILE" ] && [ $(( $(date +%s) - ${STARTED:-0} )) -gt $FB_MAX ]; then
    echo "$(date '+%F %H:%M') 7 h 40 min on air – reconnecting before Facebook's 8-hour limit"; stop_stream; sleep 0.3; start_stream
  elif [ -n "$YT_CH" ] && [ -n "$PID" ] && [ $(( $(date +%s) - ${STARTED:-0} )) -gt "$YT_GRACE" ] && [ $(( $(date +%s) - YT_LAST )) -ge 55 ] && { YT_LAST=$(date +%s); if yt_offline; then YT_BAD=$((YT_BAD+1)); else YT_BAD=0; fi; [ "$YT_BAD" -ge 3 ]; }; then
    echo "$(date '+%F %H:%M') WATCHDOG: ffmpeg is running but YouTube shows the channel OFFLINE for $YT_BAD checks – reconnecting"; YT_BAD=0; stop_stream
    if [ "$CH" = english ]; then
      # Vijay, 23 Dec 2026 ("stopping very often, your failure"): English went offline with a healthy encoder on 21, 22 (twice) and 23 Dec. In-process reconnects
      # (stop_stream; sleep; start_stream) NEVER recovered it (reconnecting every ~20 min for 6-9 h), while a FULL service restart (systemctl stop; 180 s; start) recovered it every
      # time. So the watchdog now does the full restart itself: stop, 180 s quiet, then EXIT - systemd (Restart=always, RestartSec=15, ExecStartPre git pull) starts a fresh process.
      echo "$(date '+%F %H:%M') WATCHDOG: full service restart (180 s quiet, then systemd starts a fresh process)"; sleep ${VN_YT_RECONNECT_GAP:-180}; exit 0
    fi
    sleep ${VN_YT_RECONNECT_GAP:-90}; start_stream
  elif [ -f "$PROG" ] && [ $(( $(date +%s) - $(stat -c %Y "$PROG") )) -gt 60 ]; then
    echo "$(date '+%F %H:%M') stream stalled – reconnecting"; stop_stream; sleep 2; start_stream
  elif [ "$CH" != kannada ] && [ -n "$PID" ] && kill -0 "$PID" 2>/dev/null && [ -f "$PROG" ] && wd_slow; then
    # Vijay, 18 Dec 2026 18:15: YouTube buffered for 18 min. ffmpeg was alive and its progress file fresh, but the RTMP connection was hung:
    # 2 min 17 s of video in 17 min (speed 0.14x, ~1 KB sent in 10 s). The old watchdog only noticed a progress file older than 60 s.
    echo "$(date '+%F %H:%M') WATCHDOG: sending video at under half real time for ${WD_SLOW_SECS:-90}+ s (hung connection) – reconnecting"; WD_T0=""; stop_stream; if [ "$CH" = english ]; then echo "$(date '+%F %H:%M') WATCHDOG: full service restart"; sleep ${VN_YT_RECONNECT_GAP:-180}; exit 0; fi; sleep ${VN_DROP_GAP:-45}; start_stream
  fi
  scroller_update; score_update; sleep ${NAP:-20}; NAP=20
done
