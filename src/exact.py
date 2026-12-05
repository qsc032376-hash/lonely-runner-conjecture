"""Closed-interval decision procedure for one positive integer speed tuple.

All arithmetic is rational. A missing witness here means the complete interval
intersection is empty, unlike a failed search on an arbitrary time grid.
"""

import argparse
import json
from fractions import Fraction
from math import gcd
from functools import reduce


def validate(speeds, runners):
    speeds = tuple(speeds)
    if not speeds or any(type(v) is not int or v <= 0 for v in speeds):
        raise ValueError("speeds must be nonempty positive integers")
    if type(runners) is not int or runners < 2:
        raise ValueError("runners must be an integer >= 2")
    return speeds


def valid_time(speeds, runners, t):
    speeds = validate(speeds, runners)
    t = Fraction(t)
    a, b = t.numerator, t.denominator
    return all(runners * min((a*v) % b, b - (a*v) % b) >= b for v in speeds)


def intersect(left, right):
    """Intersect sorted lists of disjoint closed intervals, keeping points."""
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        lo = max(left[i][0], right[j][0])
        hi = min(left[i][1], right[j][1])
        if lo <= hi:
            out.append((lo, hi))
        if left[i][1] < right[j][1]:
            i += 1
        else:
            j += 1
    return out


def lonely_intervals(speeds, runners):
    """Return ALL allowed intervals in [0, 1], without normalization."""
    speeds = validate(speeds, runners)
    intervals = [(Fraction(0), Fraction(1))]
    for v in sorted(set(speeds)):
        allowed = [(Fraction(runners*m + 1, runners*v),
                    Fraction(runners*(m+1) - 1, runners*v)) for m in range(v)]
        intervals = intersect(intervals, allowed)
        if not intervals:
            break
    return intervals


def witness(speeds, runners):
    """Normalize gcd for speed, then map the witness to ORIGINAL speeds."""
    speeds = validate(speeds, runners)
    g = reduce(gcd, speeds)
    intervals = lonely_intervals(tuple(v//g for v in speeds), runners)
    return intervals[0][0] / g if intervals else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("speeds", type=int, nargs="+")
    parser.add_argument("--runners", type=int, default=20)
    args = parser.parse_args()
    try:
        t = witness(args.speeds, args.runners)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps({"speeds": args.speeds, "threshold": f"1/{args.runners}",
                      "status": "witness" if t is not None else "empty_exact_intersection",
                      "time": str(t) if t is not None else None,
                      "checked": valid_time(args.speeds, args.runners, t) if t is not None else None}))
    # A general threshold experiment is NOT automatically an LRC counterexample.
    return 0 if t is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
