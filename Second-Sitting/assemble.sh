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
cat print/film.00 print/film.01 print/film.02 print/film.03 >work/original.mp4
echo '90eab7ea878a289c0c489ddf1e908ca99d2e8269dc7532e8e0dbe339bdf56312  work/original.mp4' | check_hash
if test -e Room-for-Pip-Second-Sitting.mp4; then
 cmp Room-for-Pip-Second-Sitting.mp4 work/original.mp4
 rm work/original.mp4
else
 mv work/original.mp4 Room-for-Pip-Second-Sitting.mp4
fi
