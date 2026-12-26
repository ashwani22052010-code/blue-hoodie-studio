#!/bin/bash
# FILM=ep2 studio/q.sh "set set" q,q out.png cols [ids] : quick look at shots, places side by side
cd "$(dirname "$0")/.."; rm -rf /tmp/q; mkdir -p /tmp/q
for s in $1; do (timeout 285 /opt/bl/bin/python studio/render.py quick $s $2 $5 2>&1 | grep -E 'FAIL|Error:|, line' | sort -u | head -12) & done; wait
/opt/bl/bin/python ep1/sheet.py $3 $4 $(ls /tmp/q/*.png | sort -V)
