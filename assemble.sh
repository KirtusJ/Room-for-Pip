#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p work
check_hash() {
 if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c -
 else
  shasum -a 256 -c -
 fi
}
cat print/film.00 print/film.01 print/film.02 >work/original.mp4
echo '18136e91e0743a4018d47ecbfd7609d51ae86669703fcbf9eed89cf0bce71853  work/original.mp4' | check_hash
if test -e Room-for-Pip.mp4; then
 cmp Room-for-Pip.mp4 work/original.mp4
 rm work/original.mp4
else
 mv work/original.mp4 Room-for-Pip.mp4
fi
