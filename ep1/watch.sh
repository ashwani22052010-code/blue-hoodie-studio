#!/bin/bash
# stops when every part is finished, or at once when a part other than the known old 37 fails
cd "$(dirname "$0")/.."
for i in $(seq 400); do s=$(./ci.sh); [ -n "$s" ] || { sleep 15; continue; }; f=$(echo "$s" | grep -E 'failure|cancelled|timed_out' | grep -v 160449943844); l=$(echo "$s" | awk -F'\t' '$3!="completed"' | wc -l); [ -n "$f" ] && { echo "NEW FAILURE"; echo "$f"; exit; }; [ $l = 0 ] && { echo ALL FINISHED; exit; }; sleep 15; done
