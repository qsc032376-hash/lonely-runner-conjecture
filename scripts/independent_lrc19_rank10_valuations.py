#!/usr/bin/env python3
"""Exact prime-power shift and valuation-prefix census, conditional on a residual rank-one core."""
from fractions import Fraction as Q
from math import isqrt, prod, comb
import json
b=Q(10019,95000); q0=Q(2,19); T=Q(1,6000)
n,k=20000,4; D=k*(n-1); h=Q(1,n)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1) for j in range(D//n+1)),n**(2*k))
def tail(x,c):return 2*x*(c*n*x)**(-2*k)/(2*k-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<Q(1,15000)
assert (1-Q(18,15000))*(1-b)**7*T>Q(1,15000)
def W(s,rho):return 1-s*rho if s<=9 else 1-10*rho+9*q0/17
assert all(W(s,rho)>0 for s in range(2,11) for rho in (b,q0))

def ceil(x):return -(-x.numerator//x.denominator)
def lower(p,es,k):
 m=len(es);s=11-m
 assert 1<=m<=9 and max(es)<k
 return max((1-sum(Q(ceil(rho*p**(k-e)),p**(k-e)) for e in es))*W(s,rho)-(11*(b-q0) if rho==q0 else 0) for rho in (b,q0))
def caps(p):
 out=[]
 for m in range(1,10):
  # The limit as gap grows is >T, proving termination.
  assert (1-m*b)*W(11-m,b)>T
  g=1
  while lower(p,[0]*m,g)<=T:g+=1
  out.append(g-1)
 return out

def search(p):
 cap=caps(p); best=-1; arg=None; leaves=nodes=0; max_shared=0; max_pair=0
 def rec(es):
  nonlocal best,arg,leaves,nodes,max_shared,max_pair
  nodes+=1
  if len(es)==10:
   leaves+=1
   if es[-1]>best:best=es[-1];arg=es[:]
   max_shared=max(max_shared,sum(es)+es[-1])
   max_pair=max(max_pair,sum((10-i)*e for i,e in enumerate(es)))
   return
  for gap in range(cap[len(es)-1]+1):
   new=es[-1]+gap
   if gap and lower(p,es,new)>T:continue
   rec(es+[new])
 rec([0]);return dict(p=p,local_caps=cap,max_second_exponent=best,example_valuation_prefix=arg,leaves=leaves,nodes=nodes,max_shared_exponent_sum=max_shared,max_pair_gcd_exponent_sum=max_pair)
if __name__=='__main__':
 ps=[p for p in range(2,200) if all(p%d for d in range(2,isqrt(p)+1))]
 assert len(ps)==46
 # All p>=200, if s>=2, use the p-grid and ceil(pb)/p<=b+1/200.
 large=[(1-(11-s)*(b+Q(1,200)))*W(s,b) for s in range(2,11)]
 assert min(large)>T
 rows=[search(p) for p in ps]
 G=prod(r['p']**r['max_second_exponent'] for r in rows)
 assert G==492376556490637523778377462732927633280000
 H=prod(r['p']**r['max_shared_exponent_sum'] for r in rows)
 J=prod(r['p']**r['max_pair_gcd_exponent_sum'] for r in rows)
 print(json.dumps(dict(D=D,b=str(b),T=str(T),prime_count=len(ps),large_prime_checks=len(large),rows=rows,gcd_divisor=str(G),shared_part_product_divisor=str(H),pairwise_gcd_product_divisor=str(J),nonzero=[(r['p'],r['max_second_exponent']) for r in rows if r['max_second_exponent']],nodes=sum(r['nodes'] for r in rows),leaves=sum(r['leaves'] for r in rows),status='PASS',scope='Necessary conditions on normalized rank-one residual cores, not full rank eleven or LRC19'),indent=2))
