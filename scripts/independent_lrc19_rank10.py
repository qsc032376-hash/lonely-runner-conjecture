#!/usr/bin/env python3
"""Exact arithmetic for the rank-ten upgrade; analytic proof in pass9.md."""
from fractions import Fraction as Q
from math import comb
import json
n,k=20000,4
D=k*(n-1); h=Q(1,n); delta=Q(1,19); a=delta+h; beta=delta+2*h; b=2*beta
assert 0<h<Q(1,30) and 0<b<Q(1,6)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1) for j in range(D//n+1)),n**(2*k))
def tail(x,c): return 2*x*(c*n*x)**(-2*k)/(2*k-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<1
# For m=2, ceil(m*b)=1. For m>=3, m*b+1 < m/2,
# by b<1/6 and 1<=m/3. This covers all m, not a finite sample.
assert 0<2*b<1
assert 3*b+1<Q(3,2)
# Pivot good; ten other bad events with pair intersection on pivot good >= b^2/2.
core=(1-b)-10*b*(1-b)+9*b*b/2
assert core==1-11*b+Q(29,2)*b*b
assert core>0
P=(1-b)**7*core
I=(1-eps)**18*P
assert I>eps
# All graphs on 10 vertices with missing degree <=2 are connected:
# minimum degree 7; a disconnected graph would have a component <=5.
assert 10-1-2>=10//2
# Recheck prior dichotomy constants (pass8).
A=1-2*a; q=1-A; L=q/A; H=q*(1+L**2); q0=2*delta
assert 9*b<1
low=min(1-(18-r)*eps/A-r*L/(1-eps) for r in range(9))
assert low>0
peel=(1-eps)**18*(1-9*b)**2
parallel=(1-eps)**18*(1-b)**8*(1-10*b+9*q0/17)
uniform_gap=1-9*eps/A-9*H/(1-eps)
assert peel>eps and parallel>eps and uniform_gap>0
values=dict(D=D,b=b,epsilon=eps,triple_intersection_upper=b*b/2,core_good_lower=core,torus_good_lower=P,kernel_integral_lower=I,strict_gap=I-eps,ratio=I/eps,prior_minimum_low_rank_gap=low,prior_peel_gap=peel-eps,prior_parallel_gap=parallel-eps,prior_uniform_gap=uniform_gap)
print(json.dumps({'exact':{k:str(v) for k,v in values.items()},'approx':{k:float(v) for k,v in values.items()},'status':'PASS','scope':'Rank >= 10 at D=79996 using pass8 reduction and new triple overlap lemma; no full LRC19 or Lean verification.'},indent=2))
