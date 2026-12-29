#!/bin/bash
# renders every chapter in two halves, one worker per half
cd "$(dirname "$0")"
for n in 0-intro 1-mercury 2-venus 3-mars 4-jupiter 5-saturn 6-uranus 7-neptune 8-earth 9-board; do python3 film.py $n part $1 2; echo "$n part $1 done $(date +%T)"; done; echo ALLDONE
