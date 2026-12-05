"""Independent verifier: no imports from the search implementation.

Recomputes exact integer residues for each supplied rational witness and checks
every subset in the stated domain. It does not trust counts or coverage masks
from the producer. A passing certificate is sufficient even if the producer's
endpoint-completeness argument is wrong.
"""

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path


def verify(cert):
    if cert.get("schema") != "lrc-bounded-cover-v1":
        raise ValueError("unsupported schema")
    if cert.get("family") != "all_distinct_positive_subsets":
        raise ValueError("unsupported family")
    n, k, bound = (cert[key] for key in ("runners", "nonzero_speed_count", "max_speed"))
    if any(type(x) is not int for x in (n, k, bound)) or not (n >= 2 and 1 <= k <= bound):
        raise ValueError("invalid scope")
    if cert["expected_cases"] != comb(bound, k):
        raise ValueError("incorrect expected case count")
    times = [Fraction(t) for t in cert["witnesses"]]
    if not times or times != sorted(set(times)) or not all(0 < t < 1 for t in times):
        raise ValueError("witness list must be sorted, unique and inside (0,1)")
    covered_speed_masks = []
    for t in times:
        a, b = t.numerator, t.denominator
        mask = 0
        for v in range(1, bound+1):
            residue = (v*a) % b
            # Equivalent to distance >= 1/n, with equality included.
            if b <= n*residue and n*residue <= (n-1)*b:
                mask |= 1 << (v-1)
        covered_speed_masks.append(mask)
    checked = 0
    digest = hashlib.sha256()
    for speeds in combinations(range(1, bound+1), k):
        subset = sum(1 << (v-1) for v in speeds)
        for t, covered in zip(times, covered_speed_masks):
            if subset & covered == subset:
                digest.update((",".join(map(str, speeds)) + ":" + str(t) + "\n").encode())
                break
        else:
            raise ValueError(f"uncovered speed tuple: {speeds}")
        checked += 1
    if digest.hexdigest() != cert["assignment_sha256"]:
        raise ValueError("assignment digest mismatch")
    return {"status": "PASS", "runners": n, "nonzero_speed_count": k,
            "max_speed": bound, "checked_cases": checked,
            "witness_count": len(times), "assignment_sha256": digest.hexdigest(),
            "scope": "finite bounded-speed family; no unbounded conclusion"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(json.loads(args.certificate.read_text())), indent=2))
