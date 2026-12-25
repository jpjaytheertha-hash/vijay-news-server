#!/usr/bin/env bash
# Remove ONE repeated voice line from the finished civic promo without re-voicing it (Vijay, 25 Dec 2026 13:52: "a line repeats in the
# civic sense promo - fix it"). The Gemini voice said "Even an ambulance cannot pass." twice (20.60-22.08 s and 22.62-24.24 s).
# Audio: drop 22.24-24.64 s (second copy + its gap, 0.2 s cross-fade). Video: drop 23.04-25.44 s = the end of the B-roll block, which
# stops exactly on the next shot change, so there is no visible jump and everything after stays in sync (2.40 s = 60 frames shorter).
# Built in small pieces (video before the cut, video after it, audio alone) so it needs little memory.
# usage: trim_repeat.sh IN.mp4 OUT.mp4
set -euo pipefail
IN=$1; OUT=$2
A1=22.34; A2=24.54; XF=0.2; V1=23.04; V2=25.44
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
ENC=(-an -r 25 -c:v libx264 -preset fast -threads 2 -crf 16 -maxrate 12M -bufsize 24M -profile:v high -level 4.0 -pix_fmt yuv420p -g 50 -bf 2)
ffmpeg -y -v error -i "$IN" -t "$V1" "${ENC[@]}" "$W/p1.mp4"
ffmpeg -y -v error -ss "$V2" -i "$IN" "${ENC[@]}" "$W/p2.mp4"
printf "file '%s'\nfile '%s'\n" "$W/p1.mp4" "$W/p2.mp4" > "$W/list.txt"
ffmpeg -y -v error -f concat -safe 0 -i "$W/list.txt" -c copy "$W/video.mp4"
ffmpeg -y -v error -i "$IN" -vn -filter_complex "[0:a]atrim=0:$A1,asetpts=PTS-STARTPTS[a1];[0:a]atrim=$A2,asetpts=PTS-STARTPTS[a2];[a1][a2]acrossfade=d=$XF:c1=tri:c2=tri[a]" \
  -map "[a]" -c:a aac -b:a 192k -ar 44100 -ac 2 "$W/audio.m4a"
ffmpeg -y -v error -i "$W/video.mp4" -i "$W/audio.m4a" -map 0:v -map 1:a -c copy -movflags +faststart "$OUT"
