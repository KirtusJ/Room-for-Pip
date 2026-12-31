#!/bin/bash
set -euo pipefail
H=${HUMBOLDT:-./Humboldt/humboldt}
for p in cues press; do
 cat src/00-tools.hum radio/"$p".hum >work/"$p".txt
 "$H" make "work/$p.txt" "work/$p.hb"
 "$H" code "work/$p.hb" "work/$p.eh"
done
"$H" run work/cues.hb work/negative >work/cues
"$H" run work/press.hb --steps 5000000000 work/cues >work/sound.raw
test "$(wc -c <work/sound.raw)" = 17280000
ffmpeg -loglevel error -y -f s16le -ar 24000 -ac 2 -i work/sound.raw work/sound.wav
