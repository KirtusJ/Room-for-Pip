#!/bin/bash
set -euo pipefail
python access/write.py
printf "file 'reel%s.mp4'\n" 1 2 3 4 5 >out/show.txt
if test -n "${1:-}"; then
 sound="$1"
 music=(-c:a copy)
else
 sound=work/mix.wav
 music=(-c:a aac -b:a 256k -ar 48000)
fi
ffmpeg -loglevel error -y -f concat -safe 0 -i out/show.txt -i "$sound" -i access/Room-for-Pip.en.srt -f ffmetadata -i access/chapters.txt -map 0:v:0 -map 1:a:0 -map 2:s:0 -map_metadata 3 -map_chapters 3 -c:v copy "${music[@]}" -c:s mov_text -metadata:s:a:0 language=und -metadata:s:a:0 handler_name='Music and effects' -metadata:s:s:0 language=eng -metadata:s:s:0 handler_name='English SDH' -disposition:s:0 0 -movflags +faststart out/Room-for-Pip.mp4
python access/optional.py out/Room-for-Pip.mp4
