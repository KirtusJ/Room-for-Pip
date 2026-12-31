#!/usr/bin/env bash
# Launch from the root of an extracted Room-for-Pip-Replay after replay.sh verify.
set -euo pipefail
dir=$(cd "$(dirname "$0")" && pwd)
test -s work/negative
test -s work/exam.hb
test -s work/cues
source studio.env
python "$dir/challenge.py"
sed 's@work/exam.hb@work/blocking.hb@g' qa/mutations.py >work/blocking-tests.py
python work/blocking-tests.py
if [ "${1:-}" = geometry ]; then
 python set/export.py
 python "$dir/geometry.py"
fi
