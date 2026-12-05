# K18 independent audit pass 5 — PDD exponent and acceleration index

Date 2026-12-05. Upstream pinned ce90a919f375cc6b2a72b9d4efe2ee3a8791472a, K18Sieve.lean section 1. No complete K18 prime gate is claimed.

## Closed form for Lemma 3.1
For b>=0 and k>=1 integers, let E(b,k)=min_{a>=0 integer}(max(ka,b)-(k-1)a). Since the expression is max(a,b-(k-1)a), it is at least b/k for every real a>=0. On integer a the expression is integral, hence at least ceil(b/k). At a=ceil(b/k) it equals a, proving E(b,k)=ceil(b/k). The minimizer is in 0..b as required by upstream pddExp. This proof also covers b=0 and k=1.

Let P be a positive integer product of speeds, F=D*product_{q in Q} q with distinct primes Q coprime to D, and F|P. Suppose d divides k selected coordinates. Then d^k|P. For any prime p, set a=v_p(d), b=v_p(F). Then v_p(P)>=max(ka,b)>=(k-1)a+ceil(b/k). Consequently d^(k-1) * product_p p^ceil(v_p(F)/k) divides P. For p in Q the exponent equals 1, recovering upstream Lemma 3.1 exactly. This is unconditional as a divisibility implication, but using Q in the actual K18 bound requires the corresponding divisibility gates to have already been established or a justified noncircular bootstrap.

A useful exact alternative when d is known is lcm(d^k,F)|P, which can retain more prime-power information than the uniform residual formula. Neither observation by itself supplies the geometric product upper bound.

## Numerical checks
The script exhaustively checked 4626 pairs (b,k) in 0..256 times 1..18 against the original finite minimization. With D18=232792560, the residual D for k=1 is 232792560; k=2,3 gives 19399380; k>=4 gives 9699690. The six accelerated rows q=313,317,331,347,349,383 have identical digest strings in the pinned master ledger and acceleration index. Reported counts sum to 28,606,940,483 K rows and 27,465,097 K-1 rows, total 28,634,405,580. The hashes have not been recomputed from artifacts; the rows have not been replayed. These are author-reported counts, not independently enumerated rows. Reproduce: node scripts/audit_k18_pdd.mjs /path/to/data/k18_primes.tsv /path/to/data/accel_packages_sha256.tsv. Output: results/audit-k18-pdd.json.

## Evidence and critical path
The upstream release page confirms its scenario bound 607.814054 at (5,7), claimed ceiling 609.3, and standing H5 sampled cross-checks. The Zenodo version record and pinned raw PDF still could not be opened in the current web session; no binary release archive was obtained. The earlier audit's 0/102 fully independent gate count remains unchanged. Missing items: actual scenario table and determinant caps; complete per-cell and staged budget certificates; full tree/census and shard evidence with completeness accounting; lower-runner proofs; fresh Lean compilation. Do not treat a matching hash string, a status label, or a valid conditional theorem as an independent proof of its premises. This pass establishes the PDD arithmetic lemma, not the complete product upper bound. No 20-runner work performed.
