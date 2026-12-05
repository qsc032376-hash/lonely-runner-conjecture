#!/usr/bin/env python3
"""Exact discrete grid overlap certificate for the residual rank-one core."""
from fractions import Fraction as Q
from math import comb
import json
b=Q(10019,95000); beta=b/2; T=Q(1,6000)
# Certificate uses the existing pass8/12 transfer at D0=79996.
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
D0=79996
n0,k0=20000,4
h0=Q(1,n0)
def mass(n,k):
    D=k*(n-1); p=2*k
    return Q(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1)),n**p)
def tail(n,k,h):
    p=2*k
    return (2*h*(Q(313,100)*n*h)**(-p)/(p-1)+2*Q(1,30)*(Q(2*n,30))**(-p)/(p-1))/mass(n,k)
eps0=tail(n0,k0,h0)
assert eps0<Q(1,15000)
assert (1-Q(18,15000))*(1-b)**7*T>Q(1,15000)
# Grid order >=5000 ensures individual bad-grid fractions <= b+1/5000.
cut=5000
threshold=(10*(b+Q(1,cut))-1+T/(1-b))/9
best=None; tested=0
for j in range(400,521):
    a=Q(j,10000); h=beta-a
    if not 0<h<Q(1,30): continue
    for k in range(1,9):
        lim=min(600,(best[0]//k+1) if best else 600)
        for n in range(2,lim+1):
            D=k*(n-1)
            if 2*a<=0 or (2*a)**2<=threshold:continue
            if Q(313,100)*n*h<=1:continue
            ep=tail(n,k,h);tested+=1
            if ep>=1:continue
            L=((2*a)**2-ep)/(1-ep)
            if L>threshold:
                candidate=(D,n,k,a,ep,L)
                if best is None or candidate<best:best=candidate
                break
assert best is not None
D,n,k,a,ep,L=best
assert D<cut and 0<ep<1
fibre=1-10*(b+Q(1,cut))+9*L
core=(1-b)*fibre
assert core>T
# Regression tests for cross-component modular elimination.
from math import gcd
checks=0
for d in (5003,5009,10007,5003**2):
    assert d>=cut and all(d%p for p in range(2,D+1))
    for A,B,C,F in [(1,2,3,4),(D,D-1,D-2,D-3),(2,-3,5,-7)]:
        assert all(gcd(z,d)==1 for z in (A,B,C,F))
        w=11; u=(-B*w*pow(A,-1,d))%d; v=(-F*w*pow(C,-1,d))%d
        assert (A*F*u-B*C*v)%d==0
        assert max(abs(A*F),abs(B*C))<=D*D
        checks+=1
# Nonunit coefficients and frequencies, with sufficiently long grid periods.
d=20014; w=6; u=-12; v=-8; A,B,C,F=2,4,6,8
assert (A*u+B*w)%d==0 and (C*v+F*w)%d==0
assert min(d//gcd(x,d) for x in (u,v,w))>=cut
assert (A*F*u-B*C*v)%d==0
checks+=1
out=dict(D0=D0,grid_modulus_min=cut,D=D,n=n,k=k,narrow_radius=str(a),h=str(beta-a),epsilon=str(ep),epsilon_approx=float(ep),pair_overlap_lower=str(L),pair_overlap_lower_approx=float(L),pair_threshold_approx=float(threshold),fibre_good_lower_approx=float(fibre),core_good_lower_approx=float(core),core_good_threshold=str(T),ratio_coefficient_cap=D*D,parameter_tests=tested,elimination_regression_checks=checks,status='PASS',scope='Necessary modular short relations for residual rank-one cores; no rank eleven or full LRC19')
print(json.dumps(out,indent=2))
