#!/bin/bash
set -eu
# Music is a licensed project input. The replay also supports the master audio from the release print.
ffmpeg -loglevel error -y -i score.wav -i work/sound.wav -filter_complex '[0:a]highpass=f=45,volume=16dB,acompressor=threshold=0.108:ratio=2.4:attack=10:release=290:makeup=1.36,afade=t=in:d=0.5,afade=t=out:st=178.45:d=1.55[m];[1:a]aresample=48000,highpass=f=70,lowpass=f=8200,acompressor=threshold=0.095:ratio=3:attack=3:release=78:makeup=1.56,aecho=0.91:0.95:63|101|167|212:0.11|0.07|0.04|0.023,volume=3dB[e];[m][e]amix=inputs=2:normalize=0:duration=first,volume=2.5dB,aresample=192000,alimiter=limit=0.722:attack=5:release=82:level=0:latency=1,aresample=48000,atrim=end_sample=8640000[a]' -map '[a]' -ar 48000 -c:a pcm_s16le work/mix.wav
ffmpeg -hide_banner -i work/mix.wav -af ebur128=peak=true -f null - 2>work/level.log
tail -15 work/level.log
