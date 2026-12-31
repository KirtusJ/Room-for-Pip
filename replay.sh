#!/bin/bash
# Run from the project root. See README.md for generated file locations.
set -euo pipefail
source studio.env
mkdir -p work out
H=${HUMBOLDT:-./Humboldt/humboldt}
case "${1:-verify}" in
 verify)
  bash build.sh
  bash effects.sh
  "$H" make qa/exam.hum work/exam.hb
  "$H" code work/exam.hb work/exam.eh
  python qa/mutations.py
  python qa/continuity.py
  sha256sum -c audit/regression.sha256
  ;;
 sample)
  python project.py 1289 1358 2688 out/Flip.mp4
  ;;
 render)
  test -f "${2:?Supply the path to the original film to reuse its audio}"
  audio=$(realpath "$2")
  if [ "$audio" = "$PWD/out/Room-for-Pip.mp4" ]; then
   echo 'Keep the original outside out/ to avoid overwriting the input.' >&2
   exit 1
  fi
  bash shoot.sh
  bash join.sh "$audio"
  ;;
 check)
  python qa/frames.py 1 2 3 4 5 out/Room-for-Pip.mp4
  python qa/sound.py out/Room-for-Pip.mp4
  python qa/table.py
  ;;
 set) bash make-set.sh 353 1983 3793 ;;
 poster) bash lobby/run.sh 3072 ;;
 album) python album/print.py ;;
 *) echo 'Choose verify, sample, render, check, set, poster or album' >&2; exit 1;;
esac
