#!/usr/bin/env bash
# Usage: contact_sheet.sh <video> [out.jpg]
# Makes one grid image (2 frames per second, vertical frames) so a clip can be reviewed at a glance.
set -e
in="$1"; out="${2:-contact_sheet.jpg}"
[ -f "$in" ] || { echo "file not found: $in"; exit 1; }
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
echo "duration: ${dur}s"
ffmpeg -v error -y -i "$in" -vf "fps=2,scale=216:-1,tile=10x2" -frames:v 1 "$out"
echo "saved: $out (frames left to right, top to bottom, 0.5s apart)"
