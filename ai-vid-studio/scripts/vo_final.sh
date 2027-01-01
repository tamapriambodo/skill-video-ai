#!/bin/bash
set -e
# Run from a kit job directory.
. ./job.sh
delay_ms=$(awk -v offset="$OFFSET" 'BEGIN { printf "%d", offset * 1000 }')
ffmpeg -y -loglevel error -i vo_proc.wav \
  -af "adelay=${delay_ms}:all=1,apad=whole_dur=$DUR" \
  -ar 48000 -ac 2 vo_final.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 vo_final.wav
