#!/bin/bash
cd "$(dirname "$0")/.."; git fetch -q origin '+refs/heads/voice-*:refs/remotes/origin/voice-*'; rm -rf /tmp/v; mkdir -p /tmp/v
for b in $(git branch -r | grep -o 'origin/voice-.*'); do git archive $b | tar x -C /tmp/v; done; cp /tmp/v/*_raw.wav ep1/audio/
/opt/bl/bin/python -c "
import json,glob
d={}; [d.update(json.load(open(f))) for f in glob.glob('/tmp/v/takes_*.json')]
import sys; sys.path.insert(0,'ep1'); from script import L
print(len(d),'of',len(L),'missing',[l['id'] for l in L if l['id'] not in d])
for l in L:
    x=d.get(l['id'])
    if x and (x['match']<.86 or x['score']<.8): print(l['id'],x['match'],x['score'],x['f0'],x['dur'],'|',l['tx'],'|',x['heard'])
"
