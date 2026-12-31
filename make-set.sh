#!/bin/bash
set -eu
(source studio.env; python set/export.py)
blender -t 3 -b --factory-startup --python-exit-code 1 -P set/studio.py >work/set.log 2>&1
blender -t 3 -b out/Portrait-Room.blend --python-exit-code 1 -P set/check.py -- "$@" >work/set-check.log 2>&1
grep STAGE_OK work/set-check.log
