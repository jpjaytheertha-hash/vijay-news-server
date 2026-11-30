#!/bin/bash
# VNN Kannada presenter opener (Vijay, 30 Nov 2026): Canva talking anchor (same studio style as the approved English
# presenter) + the channel's Puck greeting placed on his lips (dubsync.py: phrase level, no cuts inside a phrase),
# original BGM bed softly under it, VNN bug + Kannada lower third (kn_overlay.py, same design as English) baked in.
# Writes kannada/opener/opener.mp4 + opener/BRANDED (the renderer then adds no label of its own).
#   bash branding/vnn/presenter/make_kn_opener.sh canva_clip.mp4 puck_take.wav
set -e
CLIP="$1"; VOICE="$2"; P=$(cd "$(dirname "$0")" && pwd); R=$(cd "$P/../../.." && pwd); T=$(mktemp -d)
ffmpeg -v error -y -i "$CLIP" -vn -ac 1 -ar 22050 "$T/guide.wav"
python3 "$P/dubsync.py" "$T/guide.wav" "$VOICE" "$T/dub.wav"
python3 "$P/kn_overlay.py" "$T/ov.png"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
ffmpeg -v error -y -i "$CLIP" -loop 1 -i "$T/ov.png" -i "$T/dub.wav" -stream_loop -1 -i "$R/kannada/audio2/bed.wav" -filter_complex \
 "[0:v]fps=25,scale=1920:1080:flags=lanczos,setsar=1[v0];[v0][1:v]overlay=0:0,format=yuv420p[v];[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.2[va];[3:a]aresample=44100,volume=0.22,afade=t=in:d=0.4,afade=t=out:st=$(echo "$D-0.5"|bc):d=0.5[bg];[va][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:attack=5:release=50[a]" \
 -map "[v]" -map "[a]" -t "$D" -c:v libx264 -preset slow -crf 17 -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$R/kannada/opener/opener.mp4"
echo "VNN presenter clip (Canva) with VNN bug + Kannada lower third baked in – used as it is." > "$R/kannada/opener/BRANDED"
echo "kannada/opener/opener.mp4 written ($D s)"
