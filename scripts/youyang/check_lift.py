#!/usr/bin/env python3
"""Independent checker for one lift step of the q-prime-gate divisor tree (Youyang, LRC-19).

Written independently of lift_generic.cpp. Different algorithm: constraint propagation over
runner domains with dynamic (smallest-domain) branching, instead of fixed-order suffix pruning.

Given parent folded multisets x (mod m) and a factor d (M = m*d), it recomputes, using exact
integer arithmetic only:
  * the exact set of lifts y (mod M) of x such that every time a/M with d not dividing a is
    blocked, i.e. some y_i has 19*fold(a*y_i, M) < M   (other times reduce to level m);
  * which of them close by an unconditional leaf:
      DIV   : some prime p | M divides every y_i  (contradicts gcd(V)=1),
      TIGHT : M >= 324, 19 does not divide M, y is a unit multiple of (1..18) mod M up to signs;
  * the canonical orbit representative (lexicographically least sorted tuple) of every
    remaining lift under the units of M whose reduction mod m fixes the parent multiset.
It then compares with the claimed child list. Any mismatch -> FAILED.
"""
import sys, math, json, hashlib

K = 18

def fold(x, mod):
    x %= mod
    return min(x, mod - x)

def primes_dividing(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

class Level:
    def __init__(self, m, d):
        self.m, self.d, self.M = m, d, m * d
        M = self.M
        self.nums = [a for a in range(1, M // 2 + 1) if a % d]
        self.full = (1 << len(self.nums)) - 1
        self.cover = [0] * (M // 2 + 1)
        for v in range(M // 2 + 1):
            b = 0
            for k, a in enumerate(self.nums):
                if 19 * fold(a * v, M) < M:
                    b |= 1 << k
            self.cover[v] = b
        self.units = [a for a in range(1, M // 2 + 1) if math.gcd(a, M) == 1]
        self.pdiv = primes_dividing(M)
        self.tight = None
        if M >= 324 and M % 19:
            self.tight = self.canon(sorted(fold(i, M) for i in range(1, K + 1)), self.units)

    def canon(self, s, units):
        M = self.M
        return min(tuple(sorted(fold(a * v, M) for v in s)) for a in units)

    def lifts(self, x):
        """All covering lifts of x, by propagation + smallest-domain branching."""
        M, m, d, cover, full = self.M, self.m, self.d, self.cover, self.full
        doms = [sorted({fold(v + m * j, M) for j in range(d)}) for v in x]
        out = []
        stats = {"nodes": 0}

        def rec(assigned, doms_left, cov):
            # assigned: list of chosen values; doms_left: list of domains of unassigned runners
            stats["nodes"] += 1
            # propagation to a fixpoint
            changed = True
            while changed:
                changed = False
                need = full & ~cov
                if not need:
                    break
                union = 0
                for D in doms_left:
                    for v in D:
                        union |= cover[v]
                if need & ~union:
                    return  # some time a/M is free: witness exists
                # unit propagation: a numerator coverable by exactly one unassigned runner
                n_ = len(doms_left)
                du = []
                for D in doms_left:
                    u = 0
                    for v in D:
                        u |= cover[v]
                    du.append(u)
                pre = [0] * (n_ + 1)
                for j in range(n_):
                    pre[j + 1] = pre[j] | du[j]
                suf = [0] * (n_ + 1)
                for j in range(n_ - 1, -1, -1):
                    suf[j] = suf[j + 1] | du[j]
                for k_idx in range(n_):
                    must = need & ~(pre[k_idx] | suf[k_idx + 1])
                    if must:
                        D = doms_left[k_idx]
                        nd = [v for v in D if cover[v] & must == must]
                        if not nd:
                            return
                        if len(nd) < len(D):
                            doms_left = doms_left[:k_idx] + [nd] + doms_left[k_idx + 1:]
                            changed = True
                            break
            if not doms_left:
                if cov == full:
                    out.append(tuple(sorted(assigned)))
                return
            # branch on smallest domain
            i = min(range(len(doms_left)), key=lambda j: len(doms_left[j]))
            rest = doms_left[:i] + doms_left[i + 1:]
            for v in doms_left[i]:
                rec(assigned + [v], rest, cov | cover[v])

        rec([], doms, 0)
        return out, stats["nodes"]

    def step(self, x):
        x = sorted(x)
        stab = [a for a in self.units
                if tuple(sorted(fold(a * v, self.m) for v in x)) == tuple(x)]
        lifts, nodes = self.lifts(x)
        res = {"lifts": len(lifts), "div": 0, "tight": 0, "nodes": nodes}
        children = set()
        for y in lifts:
            if any(all(v % p == 0 for v in y) for p in self.pdiv):
                res["div"] += 1
                continue
            if self.tight is not None and self.canon(y, self.units) == self.tight:
                res["tight"] += 1
                continue
            children.add(self.canon(y, stab))
        return res, children

def read(path):
    out = []
    with open(path) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if len(t) != K:
                raise ValueError("bad line (truncated?): %r" % line)
            out.append(tuple(sorted(map(int, t))))
    return out

def main():
    # usage: check_lift.py m d parents.txt claimed_children.txt [start end]
    m, d = int(sys.argv[1]), int(sys.argv[2])
    parents = read(sys.argv[3])
    claimed = set(read(sys.argv[4]))
    if len(sys.argv) > 6:
        lo, hi = int(sys.argv[5]), int(sys.argv[6])
        parents = parents[lo:hi]
    else:
        lo, hi = 0, len(parents)
    L = Level(m, d)
    tot = {"lifts": 0, "div": 0, "tight": 0, "nodes": 0}
    got = set()
    for x in parents:
        if any(v <= 0 or v > m // 2 for v in x):
            raise ValueError("parent not folded")
        r, ch = L.step(x)
        for k in tot:
            tot[k] += r[k]
        got |= ch
    if "DUMP_CHILDREN" in __import__("os").environ:
        with open(__import__("os").environ["DUMP_CHILDREN"], "w") as f:
            for c in sorted(got):
                f.write(" ".join(map(str, c)) + "\n")
    partial = len(sys.argv) > 6
    missing = got - claimed            # recomputed child absent from claim: always fatal
    extra = claimed - got              # claimed child not produced: fatal only for a full run
    ok = not missing and (partial or not extra)
    print(json.dumps({"m": m, "d": d, "M": m * d, "parents": [lo, hi], **tot,
                      "children": len(got), "missing_from_claim": len(missing),
                      "extra_in_claim": None if partial else len(extra),
                      "status": "VERIFIED" if ok else "FAILED"}))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
