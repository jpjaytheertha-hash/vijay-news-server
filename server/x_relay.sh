#!/bin/bash
# X-only RELAY (Vijay, 22 Dec 2026): sends the English YouTube LIVE to X WITHOUT touching the main encoder.
# Runs on a SEPARATE small server. It only COPIES the public YouTube live (no re-encode, tiny CPU), so if X hangs,
# only this relay suffers - YouTube is never affected. Key file (line1 = X RTMP URL, line2 = key): ~/.vijaynews_en_x_stream
# Never prints the key.
CH_ID="${VN_CH_ID:-UCxjASXuE7XMOMKaCPmML0Cw}"; KF="$HOME/.vijaynews_en_x_stream"
[ -s "$KF" ] || { echo "no key file $KF"; exit 1; }
SU="$(sed -n 1p "$KF" | tr -d '\r')"; SK="$(sed -n 2p "$KF" | tr -d '\r')"
while true; do
  URL="$(yt-dlp -q -g -f 'best[height<=1080]/best' "https://www.youtube.com/channel/$CH_ID/live" 2>/dev/null | head -1)"
  if [ -z "$URL" ]; then echo "$(date '+%F %T') YouTube not live / no URL - retry in 60s"; sleep 60; continue; fi
  echo "$(date '+%F %T') relaying to X"
  ffmpeg -nostdin -loglevel warning -rw_timeout 20000000 -i "$URL" -c copy -f flv "${SU%/}/$SK" 2>&1 | sed "s#$SK#***#g"
  echo "$(date '+%F %T') relay ended - retry in 60s"; sleep 60
done
