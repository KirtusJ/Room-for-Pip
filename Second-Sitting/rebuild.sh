#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
source studio.env
H=${HUMBOLDT:-./Humboldt/humboldt}
case "${1:-verify}" in
 verify|render)
  bash build.sh
  sha256sum -c sources.sha256
  "$H" make qa/exam.hum work/exam.hb
  python qa/mutations.py
  python qa/portraits.py
  python qa/clearance.py
  "$H" make access/letters.hum work/letters.hb
  "$H" run work/letters.hb access/hearing.txt >work/cues.srt
  cmp work/cues.srt access/Room-for-Pip.en.srt
  ffmpeg -v error -y -i stereo.flac work/mix.wav
  if [ "${1:-verify}" = render ]; then
   bash shoot.sh
   bash join.sh
   bash rebuild.sh check
  fi ;;
 check)
  python qa/frames.py 1 2 3 4 5 out/Room-for-Pip.mp4
  python qa/sound.py out/Room-for-Pip.mp4 ;;
 *) echo "Use verify, render or check" >&2; exit 2 ;;
esac
