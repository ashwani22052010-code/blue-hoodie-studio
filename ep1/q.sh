#!/bin/bash
# q.sh "set set.." q out cols [ids] : quick look, sets side by side
cd "$(dirname "$0")/.."; rm -rf /tmp/q; mkdir -p /tmp/q
for s in $1; do (timeout 285 /opt/bl/bin/python ep1/render.py quick $s $2 $5 2>&1 | grep -E 'FAIL|Error |^[A-Za-z]*Error' | sort -u -k4 | head -12) & done; wait
/opt/bl/bin/python ep1/sheet.py $3 $4 $(ls /tmp/q/*.png | sort -V)
