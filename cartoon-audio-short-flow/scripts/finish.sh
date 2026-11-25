#!/usr/bin/env bash
# Usage: finish.sh picture.mp4 mix.wav "Title" [out.mp4]
# One linear gain to about -14 LUFS + a -1 dBFS peak limiter, picture scaled/cropped to 1080x1920 at 30 fps,
# H.264 CRF 17 + AAC, then freeze/black and loudness QA and a QA contact sheet.
set -e
pic="$1"; mix="$2"; title="${3:-Cartoon short}"; out="${4:-out/short.mp4}"
[ -f "$pic" ] && [ -f "$mix" ] || { echo "usage: finish.sh picture.mp4 mix.wav \"Title\" [out.mp4]"; exit 1; }
mkdir -p "$(dirname "$out")"

dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$mix")
pdur=$(ffprobe -v error -show_entries stream=duration -select_streams v:0 -of csv=p=0 "$pic")
echo "voice/mix length: ${dur}s | picture length: ${pdur}s"
awk -v p="$pdur" -v d="$dur" 'BEGIN{ if (p+0 < d-0.1) print "WARNING: the picture is shorter than the voice; the last frame will freeze." }'

# measure integrated loudness of the mix, then apply ONE linear gain to -14 LUFS
lufs=$(ffmpeg -nostats -i "$mix" -af ebur128=peak=true -f null - 2>&1 | awk '/I:/ && /LUFS/ {v=$2} END{print v}')
[ -n "$lufs" ] || { echo "could not measure loudness"; exit 1; }
gain=$(awk -v l="$lufs" 'BEGIN{printf "%.2f", -14 - l}')
echo "mix loudness ${lufs} LUFS -> linear gain ${gain} dB (target -14 LUFS)"

ffmpeg -v error -y -i "$pic" -i "$mix" -map 0:v:0 -map 1:a:0 \
  -vf "scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration=2,format=yuv420p" \
  -af "volume=${gain}dB,alimiter=limit=0.891:level=0" \
  -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -ar 48000 -t "$dur" \
  -movflags +faststart -metadata title="$title" "$out"
echo "encoded: $out"

echo "--- QA ---"
echo "freeze (spans of 0.4 s or more need a fix):"
ffmpeg -nostats -i "$out" -vf freezedetect=n=-50dB:d=0.4 -an -f null - 2>&1 | grep -E "freeze_(start|duration)" || echo "  none"
echo "black frames:"
ffmpeg -nostats -i "$out" -vf blackdetect=d=0.1:pix_th=0.05 -an -f null - 2>&1 | grep -E "black_start" || echo "  none"
echo "output loudness:"
ffmpeg -nostats -i "$out" -af ebur128=peak=true -vn -f null - 2>&1 | awk '/Integrated loudness/{f=1} f && /I:|Peak:/ {print "  " $0}' | tail -2

odur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")
sheet="$(dirname "$out")/qa_sheet.jpg"
fps=$(awk -v d="$odur" 'BEGIN{f=40/d; if (f>2) f=2; printf "%.3f", f}')
ffmpeg -v error -y -i "$out" -vf "fps=${fps},scale=216:-1,tile=10x4" -frames:v 1 "$sheet"
echo "qa sheet: $sheet (frames left to right, top to bottom, every $(awk -v f=$fps 'BEGIN{printf "%.2f", 1/f}') s)"
