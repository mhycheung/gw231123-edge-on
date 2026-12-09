#!/bin/bash
# S1 step 3: download every file of S1/api/download_plan.json into data/t04-gwtc-merger-incl/pe,
# 8 in parallel, resumable (curl -C -), 5 retries per call, up to 3 passes.
# Run from the repo root: bash tasks/t04-gwtc-merger-incl/S1/s1_download.sh
set -u
S1=tasks/t04-gwtc-merger-incl/S1
PE=data/t04-gwtc-merger-incl/pe
python3 -c "
import json; p=json.load(open('$S1/api/download_plan.json'))
for n,e in sorted(p.items()): print(e['file'], e['url'])" > $S1/api/urls.txt
for pass in 1 2 3; do
  cat $S1/api/urls.txt | xargs -P 8 -L 1 bash -c 'f=$0; u=$1; [ -f "'$PE'/$f" ] && exit 0;
    curl -sSL -C - --retry 5 --retry-delay 10 -o "'$PE'/$f.part" "$u" && mv "'$PE'/$f.part" "'$PE'/$f" || echo "FAIL pass '$pass' $f"' 2>&1 \
    | grep -v "^$" || true
  # keep only lines whose final file is missing for the next pass
  awk -v pe=$PE '{ cmd="test -f " pe "/" $1; if (system(cmd)!=0) print }' $S1/api/urls.txt > $S1/api/urls_missing.txt
  n=$(wc -l < $S1/api/urls_missing.txt); echo "after pass $pass: $n missing"
  [ "$n" = 0 ] && break
  cp $S1/api/urls_missing.txt $S1/api/urls.txt
done
