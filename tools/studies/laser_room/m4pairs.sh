#!/bin/bash
# run motor4.py over every head pair pair3.py kept (pairs_any.json), P at a time. ROOM_OUT = the folder with occ2.npz and pairs_any.json
export S=${ROOM_OUT:-/tmp/laser_room}
export TOL HID NDIR
cd "$(dirname "$0")/../../../cad/knob-param"
mkdir -p $S/m4p
python3 -c "
import json
for i,(sp,a,b) in enumerate(json.load(open('$S/pairs_any.json'))):
    print(i, json.dumps([[a[1],a[2],a[3]],[b[1],b[2],b[3]]]).replace(' ',''))
" > $S/m4p/list.txt
cat $S/m4p/list.txt | xargs -P ${P:-4} -L 1 bash -c 'HEADS="$1" TOL=${TOL:-5} HIDDEN_ONLY=${HID:-1} NDIR=${NDIR:-1500} OCC=$S/occ2.npz ROOM_OUT=$S/m4p/p$0_ nice -n 10 .venv/bin/python ../../tools/studies/laser_room/motor4.py > $S/m4p/out$0.txt 2>&1'
