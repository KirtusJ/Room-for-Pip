#!/bin/bash
set -euo pipefail
mkdir -p work out
H=${HUMBOLDT:-./Humboldt/humboldt}
cat src/*.hum >work/studio.txt
"$H" make work/studio.txt work/picture.hb
"$H" code work/picture.hb work/picture.eh
"$H" run work/picture.hb >work/negative.part
mv work/negative.part work/negative
wc -c work/negative work/picture.hb work/picture.eh
