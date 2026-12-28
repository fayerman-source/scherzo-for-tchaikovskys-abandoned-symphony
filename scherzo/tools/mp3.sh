#!/bin/bash
# usage: tools/mp3.sh piece.py out.mp3 [out.json]   render, then one fixed gain (no compression): peak at -1.5 dB, 256k mp3
H="$(cd "$(dirname "$0")" && pwd)"; T="${TMPDIR:-/tmp}"; W="$T/mp3-$$.wav"
"$H/../../tools/mamba/envs/snd/bin/python3" -W ignore "$H/render.py" "$1" "$W" $3 || exit 1
PK=$(ffmpeg -hide_banner -nostats -i "$W" -af ebur128=peak=true -f null - 2>&1 | sed -n 's/.*Peak: *\(-\?[0-9.]*\) dBFS.*/\1/p' | tail -1)
G=$(python3 -c "print(round(-1.5-($PK),2))")
ffmpeg -loglevel error -y -i "$W" -af "volume=${G}dB" -map_metadata -1 -c:a libmp3lame -b:a 256k "$2" && rm -f "$W"
ffmpeg -hide_banner -nostats -i "$2" -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2 | tr '\n' ' '; ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
