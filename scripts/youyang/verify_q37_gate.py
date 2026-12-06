#!/usr/bin/env python3
"""Full-chain verifier for the q=37 prime gate certificate (Youyang, independent LRC-19).

Claim checked: a primitive 19-runner counterexample V (18 distinct positive integer speeds,
gcd(V)=1, no t with min ||v_i t|| >= 1/19) has some speed divisible by 37.

Certificate = three folded orbit lists
   L111 (mod 111), L333 (mod 333), L999 (mod 999, must be EMPTY)
and the divisor chain 37 -x3-> 111 -x3-> 333 -x3-> 999.

This script trusts NOTHING from the generator except these lists:
 * the root set mod 37 is recomputed from scratch (exact-cover argument, checked by code);
 * each step is recomputed by check_lift.Level (independent propagation search), and the
   union of recomputed children must EQUAL the claimed list (no omission, no extras);
 * closures are recomputed: uncovered time a/M (explicit witness), all entries divisible by a
   prime p | M (contradicts gcd=1), tight orbit at M>=324 with 19 not dividing M (tight lemma,
   docs/audit-k18-pass3.md, independently proved there).
Chunked results from runcheck.sh may be reused via --chunks DIR (the chunk JSON + children
files are re-validated: ranges must tile [0,N) exactly and every chunk must be VERIFIED).
Outputs VERIFIED / FAILED. Only assumption: tight lemma (proved) and WLOG primitivity.
"""
import sys, os, json, glob, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_lift import Level, read, fold, K

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def root37():
    q = 37
    # every unit numerator a in 1..18 must be blocked: 19*fold(a v,37) < 37 <=> fold(a v)=1.
    cov = {v: [a for a in range(1, 19) if 19 * fold(a * v, q) < q] for v in range(1, 19)}
    assert all(len(c) == 1 for c in cov.values()), "each class must block exactly one time"
    assert sorted(c[0] for c in cov.values()) == list(range(1, 19)), "classes partition times"
    # 18 runners, 18 times, each runner blocks exactly one time -> each class exactly once.
    # (class 0 excluded by the hypothesis 37 does not divide any speed.)
    return [tuple(range(1, 19))]

def step(m, d, parents, claimed, chunkdir=None):
    L = Level(m, d)
    got = set()
    stats = {"lifts": 0, "div": 0, "tight": 0}
    if chunkdir:
        spans = []
        for j in glob.glob(os.path.join(chunkdir, "*.json")):
            r = json.load(open(j))
            if r["status"] != "VERIFIED" or r["m"] != m or r["d"] != d:
                raise SystemExit("FAILED: bad chunk %s" % j)
            spans.append(tuple(r["parents"]))
            for k in stats:
                stats[k] += r[k]
            got |= set(read(j[:-5] + ".children"))
        spans.sort()
        pos = 0
        for lo, hi in spans:
            if lo != pos:
                raise SystemExit("FAILED: chunks do not tile parents at %d" % pos)
            pos = hi
        if pos != len(parents):
            raise SystemExit("FAILED: chunks cover %d of %d parents" % (pos, len(parents)))
    else:
        for x in parents:
            r, ch = L.step(x)
            for k in stats:
                stats[k] += r[k]
            got |= ch
    claimed_set = set(claimed)
    if len(claimed_set) != len(claimed):
        raise SystemExit("FAILED: duplicate entries in claimed list mod %d" % (m * d))
    if got != claimed_set:
        raise SystemExit("FAILED: mod %d recomputed %d children, claimed %d, missing %d, extra %d"
                         % (m * d, len(got), len(claimed_set), len(got - claimed_set),
                            len(claimed_set - got)))
    return {"step": "%d->%d" % (m, m * d), "parents": len(parents), **stats, "children": len(got)}

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("l111"); ap.add_argument("l333"); ap.add_argument("l999")
    ap.add_argument("--chunks111"); ap.add_argument("--order111")
    a = ap.parse_args()
    L111, L333, L999 = read(a.l111), read(a.l333), read(a.l999)
    out = {"gate": "q=37", "files": {p: sha(p) for p in (a.l111, a.l333, a.l999)}, "steps": []}
    out["steps"].append(step(37, 3, root37(), L111))
    P111 = L111
    if a.chunks111:
        # chunk ranges index the parent order used when the chunks were run; it must be a
        # permutation of the certified list
        P111 = read(a.order111)
        if sorted(P111) != sorted(L111):
            raise SystemExit("FAILED: chunk parent order is not a permutation of L111")
        out["order111"] = sha(a.order111)
    out["steps"].append(step(111, 3, P111, L333, a.chunks111))
    out["steps"].append(step(333, 3, L333, L999))
    if L999:
        raise SystemExit("FAILED: final level not empty")
    out["status"] = "VERIFIED"
    out["assumptions"] = ["WLOG gcd(V)=1", "tight lemma (docs/audit-k18-pass3.md, proved)"]
    out["not_assumed"] = ["LRC(18)/HypH(18)", "Silver production data", "H5"]
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
