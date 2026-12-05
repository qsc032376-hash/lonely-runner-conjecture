#!/usr/bin/env python3
"""Exact constants for sparse-circuit and connected-component constraints."""
from fractions import Fraction as Q
from math import comb
import json
n,k=10000,4
D=k*(n-1); p=2*k
h=Q(1,10000); delta=Q(1,19); a=delta+h
assert 0<h<Q(1,30)<a<Q(1,2)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
c=sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1))
Z=Q(c,n**p)
A=1-2*a; q=1-A
def tail(x,b): return 2*x*(b*n*x)**(-p)/(p-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<1 and A>8*q>0
low=q/(A*(1-eps))
high=q*(1+(q/A)**2)/(1-eps)
assert high<low
rank_gap=1-9*eps/A-3*low-6*high
assert rank_gap>0
component_lower=A**18*(1-8*q/A)**2*(1-q/A)
assert component_lower>eps
for x in range(9):
    for y in range(9):
        u=min(8,x+y); v=x+y-u
        assert (1-x*q/A)*(1-y*q/A)>=(1-u*q/A)*(1-v*q/A)
values=dict(D=D,n=n,k=k,h=h,mean=A,bad_mean=q,normalization=Z,epsilon=eps,
            exceptional_prob_upper=low,nonexceptional_prob_upper=high,
            rank_nine_gap=rank_gap,component_integral_lower=component_lower,
            component_gap=component_lower-eps)
print(json.dumps({"exact":{key:str(val) for key,val in values.items()},
                  "approx":{key:float(val) for key,val in values.items()},
                  "pair_compression_checks":81,"status":"PASS",
                  "scope":"Conditional rank-nine sparse circuits; unconditional large component; not rank>=10 or unrestricted LRC19"},indent=2))
