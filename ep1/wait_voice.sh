#!/bin/bash
R=repos/ashwani22052010-code/blue-hoodie-studio
for i in $(seq 200); do a=0; for id in 51883801793 51890400538; do n=$(gh api "$R/actions/runs/$id" --jq .status); [ "$n" = completed ] && a=$((a+1)); done; [ $a = 2 ] && break; sleep 15; done; echo voices finished
