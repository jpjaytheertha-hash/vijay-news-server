#!/bin/bash
# Type the YouTube stream key yourself (saved only on this server, readable only by you).
#   bash stream_keys.sh english   → Vijay News English (YouTube Studio of @VijayNewsEnglish > Go live > Stream > Stream key)
#   bash stream_keys.sh kannada   → Vijay News Kannada
#   bash stream_keys.sh x-english → also live on X (@VijayNews24x7): X server URL + stream key from Live Studio
CH="${1:-english}"; umask 077
if [ "$CH" = "x-english" ]; then   # X Live Studio (@VijayNews24x7) → Manage Sources → the source's key icon
  F="$HOME/.vijaynews_en_x_stream"
  echo "Paste the X RTMP SERVER URL (Vijay News on X), then Enter:"; read -r XU
  echo "Paste the X STREAM KEY, then Enter (not shown):"; read -r -s XK; echo
  [ -n "$XU" ] && [ -n "$XK" ] && printf "%s\n%s\n" "$XU" "$XK" > "$F" && echo "saved ✓" && sudo systemctl restart vijaynews-stream@english 2>/dev/null
  exit 0
fi
case "$CH" in english) F="$HOME/.vijaynews_en_streamkey"; N="Vijay News ENGLISH";; kannada) F="$HOME/.vijaynews_streamkey"; N="Vijay News (Kannada)";; *) echo "english or kannada"; exit 1;; esac
echo "Paste the STREAM KEY of $N, then Enter (not shown):"; read -r -s K; echo
[ -n "$K" ] && printf "%s" "$K" > "$F" && echo "saved ✓" && sudo systemctl restart "vijaynews-stream@$CH" 2>/dev/null; true
