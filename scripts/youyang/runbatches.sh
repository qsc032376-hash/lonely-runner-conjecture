#!/bin/bash
# usage: runbatches.sh dir m d deadline_seconds ; runs batches b_* two at a time, skipping completed ones
dir=$1; m=$2; d=$3; end=$(( $(date +%s) + $4 )); cd $dir
for f in b_*; do
  [ -f out_$f.done ] && continue
  [ $(date +%s) -ge $end ] && break
  echo $f
done | xargs -P 2 -I{} bash -c "DUMP=1 /tmp/lg $m $d < {} > out_{}.txt 2> log_{}.txt && grep -q TOTAL log_{}.txt && touch out_{}.done"
echo "done: $(ls *.done 2>/dev/null | wc -l) / $(ls b_* | wc -l)"
