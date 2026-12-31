#!/bin/bash
set -euo pipefail
source studio.env
mkdir -p out
for scene in '1 0 450' '2 450 857' '3 857 1358' '4 1358 1968' '5 1968 2160'
do
 read -r j a b <<<"$scene"
 test "$j" -ge "${1:-1}" && test "$j" -le "${2:-5}" || continue
 date -u; echo "Reel $j"
 python project.py "$a" "$b" "${WIDTH:-1920}" "out/reel$j.mp4"
 ffprobe -v error -select_streams v -show_entries stream=duration,nb_frames out/reel$j.mp4
done
date -u
