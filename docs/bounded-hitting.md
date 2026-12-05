# Bounded hitting-set verification (2026-12-05)

Let U={1,...,B}, k=19 and N=20. For rational t=a/b in lowest terms define E_t={v in U : N min((av mod b), b-(av mod b)) < b}. A k-element counterexample must intersect every E_t. Thus proving that no hitting set of size at most k exists for even a finite collection of these edges suffices to establish the bounded claim.

## Soundness

1. Generate rational left endpoints (20m+1)/(20v), 1<=v<=B and 0<=m<v. Completeness of this list is not required for a PASS: every listed time is itself a valid candidate.
2. Compute each bad-speed mask using exact integer residues. Equality is allowed.
3. If E is a subset of F, hitting E implies hitting F, so F may be discarded. Equal edges may also be merged.
4. Given a partial hitting set S, select any unhit edge E. Every hitting-set extension must contain some v in E; branch on all such v. If E is empty, no extension exists. If the remaining budget is zero and an edge remains unhit, the branch fails.
5. Memoize failed partial sets. The remaining budget is determined by |S| because each selected vertex is new. By induction on the remaining budget, a failed root excludes every hitting set of size <=19.
6. Consequently every 19-subset of U admits a witness time from the candidate collection.

## Reproduction

Run node scripts/bounded_hitting.mjs 40 from the repository root. Node.js with BigInt support is required.

The BigInt implementation was executed in a JavaScript runtime and returned PASS: 812 candidate times, 198 retained edges, 2,994,170 recursive calls and 131,282,408,400 covered combinations. See results/bounded-hitting-40.json. This is a search result, not a separately checked proof certificate. No GitHub Actions run or independent verifier run for B=40 is claimed.

## Limits

This proves a bounded family only (and its common integer multiples by scaling), not the general 20-runner conjecture. No reduction to B=40 is known here. The earlier B=26 certificate remains unchanged. Future work: independent proof-tree checker, modular lifting and justified unbounded-to-finite reduction.
