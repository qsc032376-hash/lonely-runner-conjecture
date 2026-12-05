#!/usr/bin/env python3
"""Exact constants for the torus peeling / rank-two core reduction."""
from fractions import Fraction as Q
from math import comb
import json
n,k=20000,4
p=2*k; D=k*(n-1); h=Q(1,n); delta=Q(1,19)
a=delta+h; beta=delta+2*h; b=2*beta; q0=2*delta
A=1-2*a; q=1-A
assert 0<h<Q(1,30) and beta<Q(1,2)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1)),n**p)
def tail(x,c): return 2*x*(c*n*x)**(-p)/(p-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<1 and A>0 and 9*b<1
L=q/A; H=q*(1+L**2)
low_rank_gaps=[1-(18-r)*eps/A-r*L/(1-eps) for r in range(9)]
assert min(low_rank_gaps)>0
uniform_gap=1-9*eps/A-9*H/(1-eps)
assert uniform_gap>0
peel=(1-eps)**18*(1-9*b)**2
assert Q(2,3)*q0*q0>q0/17
assert Q(3,2)*q0/18>q0/17
parallel_core=1-10*b+9*q0/17
parallel=(1-eps)**18*(1-b)**8*parallel_core
fibre_core=1-10*b+8*Q(2,3)*q0*q0
fibre=(1-eps)**18*(1-b)**8*fibre_core
for z in (peel,parallel,fibre): assert z>eps
checks=0
for x in range(10):
 for y in range(10):
  u=min(9,x+y); v=x+y-u
  assert (1-b*x)*(1-b*y)>=(1-b*u)*(1-b*v)
  checks+=1
assert 10-1-2>=10//2
vals=dict(D=D,n=n,k=k,h=h,a=a,beta=beta,mean=A,epsilon=eps,peel_integral_lower=peel,peel_gap=peel-eps,parallel_core_good_lower=parallel_core,parallel_integral_lower=parallel,parallel_gap=parallel-eps,uniform_rank_ge3_gap=uniform_gap,fibre_core_good_lower=fibre_core,fibre_integral_lower=fibre,fibre_gap=fibre-eps,minimum_low_rank_gap=min(low_rank_gaps),coefficient_cap=18**2)
print(json.dumps({'exact':{k:str(v) for k,v in vals.items()},'approx':{k:float(v) for k,v in vals.items()},'compression_checks':checks,'status':'PASS','scope':'Conditional rank-nine core reduction to a simple rank-two eleven-character block with bounded rational coordinates; not unconditional rank ten or full LRC19.'},indent=2))
