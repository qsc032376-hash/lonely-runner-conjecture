# Youyang — modular prime sieve / exact search (Independent LRC-19)

## Round 1 (2026-12-05) — q = 37 prime gate: VERIFIED
See `q37-prime-gate.md`. Ternary divisor tree 37 → 111 → 333 → 999; closures: explicit witness
times, gcd(V)=1, tight lemma (3 leaves). No LRC(18)/HypH(18), no Silver data, no H5.

### Reproduce (≈ 1 h generator + ≈ 1.5 h checker on 2 cores)
```
g++ -O2 -o /tmp/lg scripts/youyang/lift_generic.cpp
seq -s' ' 1 18 > /tmp/root37.txt                                   # root (proved unique)
DUMP=1 /tmp/lg 37 3  < /tmp/root37.txt > /tmp/p111.txt             # 65,400 orbits
# 111 -> 333 in resumable batches: split -l 3000 -d -a 3 /tmp/p111.txt /tmp/w333/b_ ;
#   scripts/youyang/runbatches.sh /tmp/w333 111 3 <seconds> ; cat /tmp/w333/out_b_*.txt > /tmp/p333.txt
DUMP=1 /tmp/lg 333 3 < /tmp/p333.txt > /tmp/p999.txt               # must be empty
# independent checker (Python), resumable chunks:
scripts/youyang/runcheck.sh 111 3 p111.txt p333.txt 1000 65400 <seconds>
python3 scripts/youyang/verify_q37_gate.py L111.txt L333.txt certificates/youyang/q37/L999.txt \
        --chunks111 /tmp/chk/111_3 --order111 P111_generator_order.txt
python3 scripts/youyang/test_checker_rejects.py P111_generator_order.txt L333.txt
python3 scripts/youyang/spot_witness.py L333.txt 1000 20261205
```
Certificate files: `certificates/youyang/q37/` (L111, L333 sorted, gz; L999 empty; generator parent order).
Without `--chunks111` the verifier recomputes 111→333 itself in one process (several hours).

### Open problems after round 1
1. q = 31: root census (46 orbits) reproduced; ×3 lift to 93 gives 14,011,742 orbits — UNKNOWN.
   Needs adaptive factor choice per node (try ×2/×5/×7, or lifting only the 3 surplus runners first).
2. Remaining primes (53, 71, 73, … ) not attempted.
3. Checker trust base: recomputation in Python, not a replayable DRAT/LRAT-style trace; a Lean or
   third-language checker would strengthen it.
4. Global reduction (which primes suffice, product bound) is Sicheng's track; this gate is one input.
