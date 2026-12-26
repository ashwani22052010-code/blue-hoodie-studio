#!/bin/bash
# watches the newest render run; stops when it is finished, or at once when a part fails
cd "$(dirname "$0")/.."
for i in $(seq 700); do s=$(./ci.sh 1); [ -n "$s" ] || { sleep 20; continue; }; f=$(echo "$s" | awk -F'\t' '$4=="failure"||$4=="timed_out"||$4=="cancelled"'); l=$(echo "$s" | awk -F'\t' '$3!="completed"' | wc -l); [ -n "$f" ] && { echo "A PART FAILED"; echo "$f"; exit; }; [ $l = 0 ] && { echo ALL FINISHED; echo "$s" | grep film; exit; }; sleep 20; done
