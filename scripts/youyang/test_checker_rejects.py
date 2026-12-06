#!/usr/bin/env python3
"""Mutation tests: the q=37 checker must reject corrupted certificates.
usage: test_checker_rejects.py P111_ORDER L333  (P111_ORDER = generator order; its first 5 parents hold the tight leaves)   (uses only cheap sub-ranges)"""
import sys, os, json, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_lift
from check_lift import Level, read
import verify_q37_gate as V

L111, L333 = read(sys.argv[1]), read(sys.argv[2])
S333 = set(L333)
res = {}

def expect_fail(name, fn):
    try:
        fn()
        res[name] = "ACCEPTED (BAD)"
    except (SystemExit, ValueError, AssertionError) as e:
        res[name] = "rejected: " + str(e)[:90]

# children of the first 5 parents (contains the 3 tight leaves); recomputed honestly
L = Level(111, 3)
kids = set()
for x in L111[:5]:
    kids |= L.step(x)[1]
assert kids <= S333
sub = sorted(kids)
assert len(sub) >= 2, "fixture must have children"
assert sum(L.step(x)[0]["tight"] for x in L111[:5]) == 3, "fixture must contain the 3 tight leaves"

def run_sub(claim, parents=L111[:5]):
    # honest step restricted to parents, compared for equality with claim
    V.step(111, 3, parents, claim)

run_sub(sub)                       # sanity: honest sub-certificate passes
res["honest_subcertificate"] = "accepted"
expect_fail("omitted_child", lambda: run_sub(sub[1:]))
expect_fail("extra_child", lambda: run_sub(sub + [tuple(range(1, 19))]))
expect_fail("duplicate_child", lambda: run_sub(sub + [sub[0]]))

# false closure rule: disable the tight leaf -> 3 tight lifts must surface and be rejected
orig = Level.__init__
def no_tight(self, m, d):
    orig(self, m, d); self.tight = None
Level.__init__ = no_tight
expect_fail("tight_rule_removed", lambda: run_sub(sub))
Level.__init__ = orig

# false closure rule: pretend 2 | M divisibility closes odd configurations (claim nothing)
expect_fail("forged_empty_level", lambda: run_sub([]))

# omitted root orbit at mod 111 (full root step recomputed, one orbit removed)
expect_fail("omitted_root_orbit", lambda: V.step(37, 3, V.root37(), L111[1:]))

# truncated file
with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
    f.write(" ".join(map(str, L333[0])) + "\n" + " ".join(map(str, L333[1][:7])) + "\n")
expect_fail("truncated_line", lambda: read(f.name))

# chunk tiling gap
d = tempfile.mkdtemp()
for lo, hi in [(0, 2), (3, 5)]:
    json.dump({"m": 111, "d": 3, "parents": [lo, hi], "lifts": 0, "div": 0, "tight": 0,
               "status": "VERIFIED"}, open(os.path.join(d, "%d.json" % lo), "w"))
    open(os.path.join(d, "%d.children" % lo), "w").close()
expect_fail("chunk_gap", lambda: V.step(111, 3, L111[:5], [], d))
# chunk marked FAILED
json.dump({"m": 111, "d": 3, "parents": [2, 3], "status": "FAILED"}, open(os.path.join(d, "2.json"), "w"))
expect_fail("chunk_failed_status", lambda: V.step(111, 3, L111[:5], [], d))

# forged non-empty final level: a claimed mod-999 child that does not exist
expect_fail("forged_final_child", lambda: V.step(333, 3, L333[:50], [L333[0]]))
# final step with honest empty claim on the same parents passes
V.step(333, 3, L333[:50], []); res["honest_final_subrange"] = "accepted"

bad = [k for k, v in res.items() if "BAD" in v]
print(json.dumps({"results": res, "status": "PASS" if not bad else "FAIL"}, indent=1))
sys.exit(1 if bad else 0)
