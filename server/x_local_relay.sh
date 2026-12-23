#!/bin/bash
# X LOCAL RELAY (Vijay, 23 Dec 2026): copies the encoder's local MPEG-TS feed (127.0.0.1:UDP, written by stream.sh when ~/.vijaynews_<ch>_x_relay exists)
# to X WITHOUT re-encoding. Runs as its own service (vijaynews-xrelay@english), so an X problem can never touch the YouTube encoder.
# Key file ~/.vijaynews_en_x_relay: line 1 = X RTMP URL, line 2 = stream key (saved by Vijay; never printed here).
CH="${1:-english}"; KF="$HOME/.vijaynews_${CH:0:2}_x_relay"; PORT="${VN_XRELAY_PORT:-23456}"
[ -s "$KF" ] || { echo "no key file $KF"; exit 1; }
SU="$(sed -n 1p "$KF" | tr -d '\r')"; SK="$(sed -n 2p "$KF" | tr -d '\r')"
while true; do
  echo "$(date '+%F %T') relay: waiting for the encoder feed on udp $PORT, sending to X"
  ffmpeg -nostdin -hide_banner -loglevel warning -fflags +genpts \
    -i "udp://127.0.0.1:$PORT?fifo_size=5000000&overrun_nonfatal=1&timeout=20000000" \
    -c copy -bsf:a aac_adtstoasc -flvflags no_duration_filesize -f flv "${SU%/}/$SK" 2>&1 | sed "s#$SK#***#g"
  echo "$(date '+%F %T') relay ended - retry in 10 s"; sleep 10
done
