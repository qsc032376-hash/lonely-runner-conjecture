# q = 37 prime gate — independent ternary divisor-tree certificate (Youyang, round 1, 2026-12-05)

Status: **VERIFIED** if and only if `scripts/youyang/verify_q37_gate.py` prints `"status": "VERIFIED"`
on the committed certificate lists. Results of the actual run are in `results/youyang/q37-gate.json`.
Assumptions used: (i) WLOG gcd(V)=1; (ii) the prime-count tight lemma, proved in
`docs/audit-k18-pass3.md` (re-checked line by line for this round). **Not** assumed: LRC(18) / HypH(18)
(no shift leaf is used), Silver's production data, H5, any upstream gate output.

## Statement
Let V = (v_1,…,v_18) be positive integers with gcd 1 such that for every real t some
||v_i t|| < 1/19 (a primitive 19-runner counterexample; distinctness is not even needed).
Then 37 divides some v_i.

## Proof
Suppose 37 divides no v_i. For an integer M and a in [1, M/2] call the time a/M *blocked by v* when
19·fold(a v, M) < M, where fold(x, M) = min(x mod M, M − x mod M). Since V is a counterexample every
time a/M is blocked by some v_i; blocking depends only on v_i mod M and up to sign.

**Symmetry.** For an integer u coprime to M, uV is again a counterexample (use time ut), so the
folded residue multiset of V mod M may be replaced by any unit image. Each property used below
(blocking pattern, divisibility of all entries by a prime p | M, tight form) is unit-invariant
for gcd(u, M)=1 (for the tight leaf choose u ≡ 1 mod 19 by CRT, see below). At each level we keep one
canonical representative (lexicographically least sorted tuple) per orbit under the units of M whose
reduction fixes the parent multiset; all lifts of a parent orbit are thus represented.

**Level 37 (root).** 19·fold(a v, 37) < 37 ⇔ fold(a v, 37) = 1 ⇔ v ≡ ±a⁻¹. So each nonzero folded class
blocks exactly one of the 18 times a/37, and the 18 classes partition them. With 18 runners every
time blocked, the folded multiset is exactly {1,…,18}. (Checked by code in `root37()`.)

**Level 111 = 37·3.** Each v ≡ ±c (mod 37) lifts to one of the three folded classes
fold(c + 37j, 111), j = 0,1,2. A lift is admissible only if every time a/111 with 3 ∤ a is blocked
(times with 3 | a equal times b/37, already handled). Exhaustive enumeration of all 3¹⁸ lifts:
2,353,961 admissible lifts; 1 has all entries divisible by 3 (contradicts gcd = 1); the rest form
**65,400** orbits (list `certificates/youyang/q37/L111.txt.gz`).

**Level 333 = 111·3.** Same procedure from each of the 65,400 parents: 132,174 admissible lifts,
0 divisibility leaves, **3 tight leaves** (a unit multiple of (1,…,18) mod 333 up to sign, closed by the
tight lemma since 333 ≥ 324 and 19 ∤ 333), and **43,973** surviving orbits (`L333.txt.gz`).

**Level 999 = 333·3.** From each of the 43,973 parents: **no admissible lift at all** — for every
branch some time a/999 is blocked by no runner, i.e. t = a/999 is an explicit witness. Contradiction. ∎

Alternative last step (also verified): lifting the 43,973 orbits by 2 to 666 leaves exactly one
admissible lift per parent and every one of them has all entries even — closed by gcd = 1.

**Tight lemma (used for 3 leaves).** If Q ≥ 324, gcd(Q,19)=1, and signed integers x_i ≡ i (mod Q)
(i = 1..18) are not all divisible by 19, some t has all ||x_i t|| ≥ 1/19. Proof in
`docs/audit-k18-pass3.md`: finite-field lemma over F_19 gives s, n with s x_i + n i ∉ {0, −1} mod 19;
t = s/19 + r/Q with r = ⌈nQ/19⌉ gives x_i t ≡ c_i/19 + δ i/(19Q) with c_i ∈ [1,17], 0 ≤ δ i ≤ 324 ≤ Q.
To apply it to a configuration that is u·(1..18) mod Q up to sign, multiply V by an integer
b ≡ u⁻¹ (mod Q), b ≡ 1 (mod 19); bV keeps the residues mod 19, so not all are divisible by 19
(gcd(V)=1), and a witness t for bV gives the witness bt for V.

## Why ternary instead of dyadic
The root {1..18} is exactly the tight configuration; the tight lemma needs modulus ≥ 324.
Dyadic lifting reaches that only at 592 = 37·16, and the repository's dyadic census already had
871,850 orbits at 148. Ternary lifting reaches 333 in two steps and the third step closes everything.

| step | generator nodes | admissible lifts | div | tight | surviving orbits |
|---|---|---|---|---|---|
| 37 → 74 (dyadic, cross-check) | 91,535 | 16,156 | 1 | 0 | 905 (matches repo) |
| 37 → 111 | 34,529,419 | 2,353,961 | 1 | 0 | 65,400 |
| 111 → 333 | 50,452,723,509 | 132,174 | 0 | 3 | 43,973 |
| 333 → 999 | 804,701,498 | 0 | 0 | 0 | 0 |
| 333 → 666 (alternative) | 10,439,421 | 43,973 | 43,973 | 0 | 0 |

## Independent checking
* Generator: `scripts/youyang/lift_generic.cpp` (C++, fixed runner order, suffix-union pruning).
* Checker: `scripts/youyang/check_lift.py` (Python, written separately; constraint propagation with
  smallest-domain branching and unit propagation on time numerators; independently recomputes leaf
  types and canonical orbits). It reproduces every count above with a different search tree.
* `verify_q37_gate.py` recomputes the root from scratch, recomputes every step and requires the
  union of recomputed children to **equal** the claimed list (no omissions, no extras, no duplicates),
  and requires the final list to be empty. Chunked runs must tile the parent range exactly.
* `test_checker_rejects.py` checks rejection of: omitted child, extra child, duplicate child,
  removed tight rule, forged empty level, omitted root orbit, truncated line, chunk gap,
  failed chunk, forged final child.

## Limits / open
* The checker recomputes rather than replaying a DRAT-style trace; its trust base is ~250 lines of
  Python plus the tight lemma. A Lean/second-language re-implementation would strengthen it.
* q = 31: root census (46 orbits) reproduced, but ternary lift to 93 yields 14,011,742 orbits —
  the three surplus runners give too much slack; needs a different adaptive strategy (open).
* This is one prime gate. It does not by itself prove LRC-19.
