"""Exhaust all k-subsets of 1..B using a complete rational endpoint set."""

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from .exact import valid_time


def candidates(bound, runners):
    # Every nonempty intersection of closed allowed intervals has a left
    # endpoint of at least one constituent interval. See docs/research.md.
    return sorted({Fraction(runners*m+1, runners*v)
                   for v in range(1, bound+1) for m in range(v)})


def generate(bound, count, runners):
    if not (runners >= 2 and 1 <= count <= bound):
        raise ValueError("require runners >= 2 and 1 <= count <= bound")
    times = candidates(bound, runners)
    masks = [0] * (bound+1)
    for v in range(1, bound+1):
        for j, t in enumerate(times):
            if valid_time((v,), runners, t):
                masks[v] |= 1 << j
    full = (1 << len(times)) - 1
    used = set()
    checked = 0
    digest = hashlib.sha256()
    for speeds in combinations(range(1, bound+1), count):
        common = full
        for v in speeds:
            common &= masks[v]
        if not common:
            # Complete endpoint search failed, but demand an independently
            # implemented interval check before making a counterexample claim.
            raise RuntimeError(f"endpoint search failed: {speeds}; run src.exact")
        j = (common & -common).bit_length() - 1
        used.add(j)
        checked += 1
        digest.update((",".join(map(str, speeds)) + ":" + str(times[j]) + "\n").encode())
    assert checked == comb(bound, count)
    return {"schema": "lrc-bounded-cover-v1", "runners": runners,
            "nonzero_speed_count": count, "max_speed": bound,
            "family": "all_distinct_positive_subsets", "expected_cases": checked,
            "candidate_count": len(times),
            "witnesses": [str(times[j]) for j in sorted(used)],
            "assignment_sha256": digest.hexdigest(),
            "scope": "Finite bounded-speed family only; not the general conjecture."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-speed", type=int, default=26)
    parser.add_argument("--speeds", type=int, default=19)
    parser.add_argument("--runners", type=int, default=20)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cert = generate(args.max_speed, args.speeds, args.runners)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"cases": cert["expected_cases"], "witnesses": len(cert["witnesses"]),
                      "certificate": str(args.output)}))


if __name__ == "__main__":
    main()
