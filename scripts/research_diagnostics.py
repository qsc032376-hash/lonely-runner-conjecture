"""Reproduce arithmetic diagnostics; decimal bounds are NOT certificates."""

import json
from decimal import Decimal, getcontext
from math import comb, lcm


def run():
    getcontext().prec = 60
    k = 19
    log_bound = k*((k-1)*Decimal(comb(k+1, 2)).ln()-Decimal(k).ln())
    forced = lcm(*range(2, k+2))
    rows = []
    for level in [1, 2, 4, 8, 16, 32, 64, 128, 256, 20]:
        q = level*23
        good = [a for a in range(q)
                if all(20*min((a*v) % q, q-(a*v) % q) >= q for v in range(1, 20))]
        rows.append({"prime": 23, "level": level, "denominator": q,
                     "witness_numerators": good,
                     "status": "grid_witness_found" if good else "grid_blocked_not_counterexample"})
    return {"runners": 20, "nonzero_speeds": 19,
            "conditional_baseline_product_bound": "(190^18/19)^19",
            "condition": "lower-runner LRC results required by the cited reduction; not verified here",
            "log_bound_decimal_approximation": str(log_bound),
            "forced_divisor": forced,
            "additional_log_prime_sum_approximation": str(log_bound-Decimal(forced).ln()),
            "decimal_warning": "60-digit estimates, not directed-rounding or formal certificates",
            "canonical_grid_checks": rows,
            "naive_lift_counts": {"level20": 20**19, "level4_plus_level5": 4**19+5**19},
            "lifting_warning": "separate enumeration is still huge; CRT join can also be huge"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
