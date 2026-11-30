#!/bin/bash
# VNN Kannada presenter opener (Vijay, 30 Nov 2026 12:18: "create one [with lip movement] and then add puck voice to it
# and sync properly"). Canva talking clip (its own voice = timing guide for the lips) + the channel's Puck greeting:
# the Puck take is time-warped (DTW on MFCCs, WSOLA stretch) onto the clip's own speech, then replaces it; the channel
# BGM bed runs softly under it. Output: kannada/opener/opener.mp4 (1920x1080, 25 fps).
#   bash branding/vnn/presenter/make_kn_opener.sh canva_clip.mp4 puck_take.wav
set -e
CLIP="$1"; VOICE="$2"; R=$(cd "$(dirname "$0")/../../.." && pwd); T=$(mktemp -d)
ffmpeg -v error -y -i "$CLIP" -vn -ac 1 -ar 22050 "$T/guide.wav"
python3 "$R/branding/vnn/presenter/dubsync.py" "$T/guide.wav" "$VOICE" "$T/dub.wav"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
ffmpeg -v error -y -i "$CLIP" -i "$T/dub.wav" -stream_loop -1 -i "$R/kannada/audio2/bed.wav" -filter_complex \
 "[0:v]fps=25,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p[v];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.2[va];[2:a]aresample=44100,volume=0.22,afade=t=in:d=0.4,afade=t=out:st=$(echo "$D-0.5"|bc):d=0.5[bg];[va][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" \
 -map "[v]" -map "[a]" -t "$D" -c:v libx264 -preset slow -crf 17 -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$R/kannada/opener/opener.mp4"
echo "kannada/opener/opener.mp4 written ($D s)"
