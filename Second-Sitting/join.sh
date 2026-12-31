#!/bin/bash
set -euo pipefail
H=${HUMBOLDT:-./Humboldt/humboldt}
"$H" make access/letters.hum work/letters.hb
"$H" make access/track.hum work/track.hb
"$H" run work/letters.hb access/hearing.txt >work/cues.srt
mv work/cues.srt access/Room-for-Pip.en.srt
printf "file 'reel%s.mp4'\n" 1 2 3 4 5 >out/show.txt
sound=work/mix.wav
music=(-c:a aac -b:a 256k -ar 48000)
ffmpeg -loglevel error -y -f concat -safe 0 -i out/show.txt -i "$sound" -i access/Room-for-Pip.en.srt -f ffmetadata -i access/chapters.txt -map 0:v:0 -map 1:a:0 -map 2:s:0 -map_metadata 3 -map_chapters 3 -c:v copy "${music[@]}" -c:s mov_text -metadata:s:a:0 language=und -metadata:s:a:0 handler_name='Music and effects' -metadata:s:s:0 language=eng -metadata:s:s:0 handler_name='English SDH' -disposition:s:0 0 -movflags +faststart work/mux.mp4
"$H" run work/track.hb work/mux.mp4 >out/release.part
mv out/release.part out/Room-for-Pip.mp4
