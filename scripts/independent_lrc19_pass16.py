#!/usr/bin/env python3
"""Exact centered-kernel certificate search. Analytic proof in pass16.md."""
from fractions import Fraction as Q
from math import comb,prod,isqrt,log
import json
N=18; delta=Q(1,19)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
def mass(n,k):
 d=k*(n-1); p=2*k
 return Q(sum((-1)**j*comb(p,j)*comb(d-j*n+p-1,p-1) for j in range(d//n+1)),n**p)
def certificate(h,n,k):
 # sin(pi*h) >= (157/50 - (22/7)^3*h^2/6)*h by Taylor's bound.
 c=Q(157,50)-Q(22,7)**3*h*h/6
 Z=mass(n,k); leak=(c*n*h)**(-2*k)
 return Z,N*leak,Z-N*leak
def search(h,max_degree):
 best=None; tests=0
 for k in range(1,41):
  limit=(best[0] if best else max_degree)//k+1
  for n in range(2,limit+1):
   D=k*(n-1)
   if best and D>best[0]:break
   c=Q(157,50)-Q(22,7)**3*h*h/6
   if c*n*h<=1:continue
   Z,leak,gap=certificate(h,n,k);tests+=1
   if gap>0:
    cand=(D,n,k)
    if best is None or cand<best:best=cand
    break
 assert best
 D,n,k=best; Z,leak,gap=certificate(h,n,k)
 assert gap>0
 return dict(D=D,n=n,k=k,h=str(h),mass=str(Z),leak_times_18=str(leak),ratio=float(Z/leak),tests=tests)
if __name__=='__main__':
 rows={}
 for r in range(10,18):
  rows[str(r)]=search(Q(1,r+1)-delta,12000)
 beta=Q(527863,10000000)
 b=2*beta
 def B(N,t):return sum((-1)**j*comb(N,j)*b**j for j in range(t+1))
 c9=min((1-9*b)**2,(1-10*b+9*Q(2,19)/17)*(1-b)**8,(1-11*b+Q(29,2)*b*b)*(1-b)**8,*[B(d+9,3 if d<5 else 5)*(1-b)**8 for d in range(3,10)])
 assert c9>0 and 9*b<1
 ind=search(beta-delta,160000)
 profile=[9,12,32,54,87,104,147,288,852]+[min(ind['D'],38697)]+[rows[str(r)]['D'] for r in range(11,18)]
 profile[9]=min(profile[9],rows['10']['D'])
 for i in range(15,-1,-1):profile[i]=min(profile[i],profile[i+1])
 R=prod(profile)
 Bmax=isqrt(17**17*R*R)
 Pmax=18**144*R**18
 out=dict(conditional_rows=rows,independent_rank10=ind,independent_beta=str(beta),C9=str(c9),profile_H17=profile,primitive_speed_bound=str(Bmax),product_bound=str(Pmax),product_bound_digits=len(str(Pmax)),log_product_bound=log(Pmax),scope='Conditional H17 full rank and product ceiling; independent rank ten remains separate')
 print(json.dumps(out,indent=2))
