#!/bin/bash
# tall 1080x1920 versions of the chapters, for clips. qt.sh WORKER NAMES...
cd "$(dirname "$0")"; w=$1; shift
for n in "$@"; do python3 film.py $n part $w 2 tall; echo "$n tall $w done $(date +%T)"; done; echo ALLDONE
