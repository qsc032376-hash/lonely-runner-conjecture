#!/usr/bin/env python3
"""Exact arithmetic checks; mathematical proof in independent-lrc19-pass12.md."""
from fractions import Fraction as Q
from math import comb,isqrt
import json
n,k=20000,4
D=k*(n-1); h=Q(1,n); delta=Q(1,19); beta=delta+2*h
q0=2*delta; b=2*beta
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1) for j in range(D//n+1)),n**(2*k))
def tail(x,c): return 2*x*(c*n*x)**(-2*k)/(2*k-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<Q(1,15000)
T=Q(1,6000)
for d in (1,2):
    assert (1-Q(18,15000))*(1-b)**(8-d)*T>Q(1,15000)
def ceil(x):return -((-x.numerator)//x.denominator)
def Wgood(s,rho):
    assert 1<=s<=10 and rho in (q0,b)
    return 1-s*rho if s<=9 else 1-10*rho+9*q0/17
# Shift at either the original or enlarged arc. At the original arc subtract
# a union bound on all eleven boundary bands to obtain enlarged goodness.
def lower(p,s):
    m=11-s
    return max((1-Q(m*ceil(p*rho),p))*Wgood(s,rho)-(11*(b-q0) if rho==q0 else 0) for rho in (q0,b))
primes=[p for p in range(2,200) if all(p%j for j in range(2,isqrt(p)+1))]
rows=[]
for p in primes:
    excluded=[s for s in range(1,11) if lower(p,s)>T]
    rows.append({'prime':p,'excluded_multiplicities':excluded})
assert all(lower(19,s)>T for s in range(2,11))
# Every p>=200: ceil(p*b)/p <= b+1/200. This uniform inequality
# is enough for all prime p>=200, without enumerating them.
large=[(1-(11-s)*(b+Q(1,200)))*Wgood(s,b) for s in range(2,11)]
assert min(large)>T
# Simple 12-character core, two pivot forest averaged over all pivot pairs
# and uniformly random stars on the other ten coordinates.
# For m=5..10 exact ceilings; m>=11 follows from ceil(m*b)/m<=b+1/11.
assert all(Q(ceil(m*b),m)<=Q(1,5) for m in range(5,11))
assert b+Q(1,11)<Q(1,5)
assert all(Q(ceil(m*b),m)==Q(1,m) for m in (2,3,4))
# Check combinatorial averaging multiplicities by enumerating actual stars.
from itertools import combinations
V=range(12); counts={t:0 for t in combinations(V,3)}
for p,q in combinations(V,2):
    rest=[i for i in V if i not in (p,q)]
    for root in rest:
        for j in rest:counts[tuple(sorted((p,q,j)))]+=1
        for j in rest:
            if j==root:continue
            for x in (p,q):counts[tuple(sorted((x,root,j)))]+=1
assert set(counts.values())=={84}
assert Q(84,660)==Q(7,55)
base=1-12*b+(30-28*Q(1,5))*b*b
assert base-Q(7,55)*b*b*4>T
assert 7*(Q(3,4)-Q(1,5))<=4
out={'D':D,'b':str(b),'epsilon':float(eps),'sufficient_core_good_measure':str(T),'prime_checks':len(primes),'prime_exclusions':rows,'p19_min_good_lower':float(min(lower(19,s) for s in range(2,11))),'p_ge_200_min_good_lower':float(min(large)),'pivot_star_configurations':660,'per_triple_count':84,'simple_core_good_if_excess_le_4':float(base-Q(7,55)*b*b*4),'simple_core_min_short_triples':8,'simple_core_weighted_necessary':'(11/20)*t1+(3/10)*t2+(2/15)*t3+(1/20)*t4 > 4','status':'PASS','scope':'Conditional restrictions on remaining rank-ten cores; not rank eleven.'}
print(json.dumps(out,indent=2))
