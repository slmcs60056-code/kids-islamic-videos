#!/bin/bash
# render.sh <three package dir> <frames dir>: four browsers side by side, one per processor core; frames already there are kept
D=$(cd "$(dirname "$0")"; pwd); N=$(node -e "const t=require('fs').readFileSync('$D/timing.js','utf8');console.log(Math.round(+/END=([\d.]+)/.exec(t)[1]*30))")
for j in 0 1 2 3; do RW=${RW:-720} K=1 node $D/render.js $1 $D/timing.js $2 $(seq $j 4 $((N-1))) & done; wait
