#!/bin/bash
cd "$(dirname "$0")/.."; mkdir -p /tmp/out/seg; git fetch -q --depth 1 origin '+refs/heads/seg-*:refs/remotes/origin/seg-*' 2>&1 | tail -1
for b in $(git branch -r | grep -o 'origin/seg-.*'); do git archive $b | tar x -C /tmp/out/seg; done; ls /tmp/out/seg | wc -l
