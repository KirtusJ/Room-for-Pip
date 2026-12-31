#!/bin/bash
set -eu
source studio.env
cat src/{00*,10*,15*,20*,30*,31*,32*,40*}.hum lobby/sitting.hum >work/poster.txt
H=${HUMBOLDT:-./Humboldt/humboldt}
"$H" make work/poster.txt work/poster.hb
"$H" code work/poster.hb work/poster.eh
"$H" run work/poster.hb >work/still
python lobby/show.py "$@"
