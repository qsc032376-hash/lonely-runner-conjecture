#!/usr/bin/env python3
"""Exact rational checks for the LRC19 kernel rank profile.
No floating point enters the assertions. The analytic proof is separate.
"""
from fractions import Fraction as F
from math import comb, prod
import json

CASES = [(2,4,9,1480),(3,3,19,1085),(4,3,30,749),
         (5,4,27,732),(6,3,50,675),(7,4,73,611),(8,4,285,552)]
DELTA=F(1,19)
assert F(157,50)-F(22,7)**3/(6*30**2)>F(313,100)

def check(r,k,n,a0):
    a=F(a0,10000); h=a-DELTA; D=k*(n-1)
    assert 0<h<a<F(1,2)
    C=F(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1)
            for j in range(D//n+1)),n**(2*k))
    assert C>0
    def tail(x,c):
        return 2*x/F(2*k-1)*(c*n*x)**(-2*k)
    eps=tail(h,2)/C
    if h<F(1,30):
        eps=min(eps,(tail(h,F(313,100))+tail(F(1,30),2))/C)
    A=1-2*a
    assert 0<eps<1
    gaps=[A-(18-j)*eps-j*(1-A)/(1-eps) for j in range(r+1)]
    assert min(gaps)>0
    return dict(rank_at_least=r+1,degree=D,k=k,n=n,a=str(a),kernel_mass=str(C),
                epsilon=str(eps),epsilon_approx=float(eps),A=str(A),
                minimum_gap=str(min(gaps)),minimum_gap_approx=float(min(gaps)))

if __name__=='__main__':
    rows=[check(*case) for case in CASES]
    degrees=[9,12]+[row['degree'] for row in rows]
    print(json.dumps(dict(rows=rows,combined_rank_profile=degrees,
          product_of_nine_infinity_bounds=prod(degrees),
          scope='Necessary conditions for hypothetical counterexamples; not unrestricted LRC19'),indent=2))
