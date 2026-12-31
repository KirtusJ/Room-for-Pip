#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p work
cat print/film.00 print/film.01 print/film.02 >work/original.mp4
echo '18136e91e0743a4018d47ecbfd7609d51ae86669703fcbf9eed89cf0bce71853  work/original.mp4' | sha256sum -c -
if test -e Room-for-Pip.mp4; then
 cmp Room-for-Pip.mp4 work/original.mp4
 rm work/original.mp4
else
 mv work/original.mp4 Room-for-Pip.mp4
fi
