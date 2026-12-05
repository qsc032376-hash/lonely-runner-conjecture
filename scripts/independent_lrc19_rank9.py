#!/usr/bin/env python3
"""Exact constants for the weighted-marginal short-relation rank bound."""
from fractions import Fraction as F
import json
D = 600_000
threshold = F(57, 2000)
p_low = F(11,400)
p_high = F(59,2000)
eps = F(1,10_000)
delta_outer = F(11,200)
# pi < 22/7, pi > 157/50; sin y <= y and sin y >= y-y^3/6.
y = F(157,50)*delta_outer
lower_sin2 = (y-y**3/6)**2
upper_bad_sin2 = F(22,133)**2
assert upper_bad_sin2 < p_low < threshold < p_high < lower_sin2
assert (D*threshold).denominator == 1
# KL divergence bound on [p_low,p_high], from h''(x)=1/[x(1-x)] >= 1/p_high.
kl_exponent = D * min(threshold-p_low,p_high-threshold)**2 / (2*p_high)
assert kl_exponent > 10
# e > 1+1+1/2+1/6+1/24 = 65/24, hence e^10>10^4.
assert F(65,24)**10 > 10_000
A_min = (1-2*delta_outer)*(1-eps)
checks=[]
for r in range(9):
    s=18-r
    union_upper = s*eps+r*(1-A_min)/(1-eps)
    assert union_upper < A_min
    checks.append({'rank':r,'free_coordinates':s,'upper_numerator':str(union_upper),'strict_gap':str(A_min-union_upper),'gap_approx':float(A_min-union_upper)})
print(json.dumps({'degree':D,'cutoff_count':int(D*threshold),'epsilon':str(eps),'A_min':str(A_min),'KL_exponent_lower':str(kl_exponent),'checks':checks,'result':'RANK_AT_LEAST_9'},indent=2))
