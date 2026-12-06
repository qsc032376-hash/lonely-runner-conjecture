#!/bin/bash
# runcheck.sh m d parents claimed chunk total deadline_s : resumable independent check, 2 workers
m=$1 d=$2 P=$3 C=$4 ch=$5 N=$6 end=$(( $(date +%s) + $7 )); D=/tmp/chk/${m}_${d}; mkdir -p $D
for ((lo=0; lo<N; lo+=ch)); do hi=$((lo+ch)); ((hi>N)) && hi=$N
  [ -f $D/$lo.json ] && grep -q VERIFIED $D/$lo.json && continue
  [ $(date +%s) -ge $end ] && break; echo "$lo $hi"; done | \
xargs -P 2 -L 1 bash -c 'DUMP_CHILDREN='$D'/$0.children python3 /home/claude/repo/scripts/youyang/check_lift.py '"$m $d $P $C"' $0 $1 > '$D'/$0.tmp && mv '$D'/$0.tmp '$D'/$0.json'
echo "verified chunks: $(grep -l VERIFIED $D/*.json 2>/dev/null | wc -l) / $(( (N+ch-1)/ch ))"
