#!/usr/bin/env python3
"""Spot check with exact rationals, independent of the fold/mask code:
 (1) random integer speed sets whose residues mod 333 are certified L333 orbits, lifted to random
     integers: a time t=a/999 with min ||v t|| >= 1/19 must exist (search all a, Fraction arithmetic);
 (2) tight leaves: integers v_i = u*i + 333*k_i: build the tight-lemma witness t = s/19 + r/Q and
     check it with Fractions.
usage: spot_witness.py L333 samples seed"""
import sys, random, json
from fractions import Fraction as F
from math import gcd, ceil

def dist(x):  # ||x|| for a Fraction
    f = x - (x.numerator // x.denominator)
    return min(f, 1 - f)

def ok(V, t):
    return all(dist(v * t) >= F(1, 19) for v in V)

L333 = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
N, rng = int(sys.argv[2]), random.Random(int(sys.argv[3]))
fails = 0
for _ in range(N):
    x = rng.choice(L333)
    V = [rng.choice([1, -1]) * v + 333 * rng.randrange(0, 50) for v in x]
    V = [abs(v) or 333 for v in V]
    if not any(ok(V, F(a, 999)) for a in range(1, 500)):
        fails += 1

# tight-lemma witnesses at Q=333 (lemma construction, F_19 search for s,n)
Q, tf, tn = 333, 0, 0
for _ in range(N):
    u = rng.choice([a for a in range(1, Q) if gcd(a, Q) == 1])
    V = [abs((rng.choice([1, -1]) * u * i) % Q + Q * rng.randrange(0, 30)) for i in range(1, 19)]
    if gcd(*V) != 1 or len(set(V)) < 18:
        continue
    tn += 1
    b = next(b for b in range(1, 19 * Q) if (b * u) % Q == 1 and b % 19 == 1)
    X = [b * v for v in V]                     # X_i = +-i mod Q
    xs = [next(i for i in range(1, 19) if (x - i) % Q == 0 or (x + i) % Q == 0) for x in X]
    # signed representatives x_i' = +-X_i with x_i' = i mod Q
    Xs = [x if (x - i) % Q == 0 else -x for x, i in zip(X, xs)]
    order = sorted(range(18), key=lambda j: xs[j])
    xi = [Xs[j] for j in order]               # xi[i-1] = i mod Q
    if all(x % 19 for x in xi):
        t = F(1, 19)
    else:
        sn = next((s, n) for s in range(1, 19) for n in range(1, 19)
                  if all((s * xi[i - 1] + n * i) % 19 not in (0, 18) for i in range(1, 19)))
        s, n = sn
        r = ceil(F(n * Q, 19))
        t = F(s, 19) + F(r, Q)
    if not ok(V, b * t):
        tf += 1
print(json.dumps({"random_L333_lifts": N, "no_witness_a_over_999": fails,
                  "tight_samples": tn, "tight_witness_failures": tf,
                  "status": "PASS" if fails == 0 and tf == 0 else "FAIL"}))
