# q = 31 diagnosis (Youyang, round 1b, 2026-12-05) — status UNKNOWN (not closed)

Generator `scripts/youyang/lift_generic.cpp`; closures are only uncovered time, gcd(V)=1, tight lemma (no HypH(18)).
Root: 46 unit orbits (15 classes forced once, 3 surplus entries), reproduced independently.

| step | parents | children (orbits) | children / parent | nodes / parent |
|---|---|---|---|---|
| 31 → 62 (full) | 46 | 740,681 | 16,102 | 198,742 |
| 31 → 93 (full) | 46 | 14,011,742 | 304,603 | 39.6 M |
| 62 → 124 (sample 300) | 300 | 260,495 | 868 | 28,739 |
| 62 → 186 (sample 300) | 300 | 1,931,970 | 6,440 | 4.5 M |
| 124 → 248 (sample 300 of the sampled children) | 300 | 5,661 | 18.9 | 4,280 |
| 248 → 496 (sample 300) | 300 | **0** | **0** | 292 |

Level 62 count vs audit-k18-pass3 (740,561 survivors + 122 HypH(18)-conditional shift leaves):
consistent; we use no shift leaves.

## Extrapolation (rough, from chained uniform samples)
Dyadic path 31 → 62 → 124 → 248 → 496 appears to close at 496, like q=37 closes at 999.
Estimated orbits: ~6.4e8 at 124, ~1.2e10 at 248, ~0 at 496. Estimated generator work
~6e12 search nodes plus ~1e10 orbit canonicalizations: order 100–300 core-hours with the current
code; an independent checker of similar cost. Needs depth-first streaming (no storage of level 248),
and a C++/Rust checker (the Python checker would be ~10x slower).
Not feasible in this 2-core session; feasible in hours on a 64-core server.

## Context: which gates are needed
Sicheng's pass35 route (induction on the number of speeds n with prime gates
K = floor(p*beta_n) and a short-relation product bound) closes large primes with single-level
covers. Small primes whose single-level cover is SAT (31, 37, ...) need divisor trees like ours.
Whether 31 is needed depends on the final n = 18 margin; pass4 shows the Silver ledger survives
omitting the pair {31, 37} at B = 608.
