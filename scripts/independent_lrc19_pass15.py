#!/usr/bin/env python3
"""Pass 15 exact arithmetic: rank-ten coefficient compression, conditional rank 14."""
from fractions import Fraction as Q
from math import comb,prod
import json

delta=Q(1,19)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)

def c9(b):
    def bonf(N,t): return sum((-1)**j*comb(N,j)*b**j for j in range(t+1))
    cases={'peeling':(1-9*b)**2,'rank1':(1-10*b+9*Q(2,19)/17)*(1-b)**8,'rank2':(1-11*b+Q(29,2)*b*b)*(1-b)**8}
    cases.update({f'uniform{d}':bonf(d+9,3 if d<5 else 5)*(1-b)**8 for d in range(3,10)})
    assert 9*b<1 and min(cases.values())>0
    return cases

def cert(n,k,h):
    D=k*(n-1); p=2*k; b=2*(delta+2*h)
    Z=Q(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1)),n**p)
    # Bound numerator by endpoint distance on grid j/32 to x=16, then 1.
    x=n*h; stop=min(Q(16),Q(n,30)); assert 0<x<stop
    total=Q(0); cells=0
    while x<stop:
        y=min(Q((32*x).__floor__()+1,32),stop)
        cap=min(Q(1),Q(22,7)*max(abs(x-round(x)),abs(y-round(y))))
        total+=cap**p*(x**(1-p)-y**(1-p)); x=y; cells+=1
    total+=stop**(1-p) # extend the small-u bound tail to infinity (overestimate)
    eps=(2*total/(n*(p-1)*Q(313,100)**p)+2*Q(1,30)*(Q(2*n,30))**(-p)/(p-1))/Z
    bounds=c9(b); C=min(bounds.values())
    assert 0<eps<1 and (1-18*eps)*C>eps
    return dict(n=n,k=k,D=D,h=str(h),b=str(b),cells=cells,epsilon=float(eps),C9=float(C),limiting_case=min(bounds,key=bounds.get),gap=float((1-18*eps)*C-eps),minor_bound=str(10**5*prod([9,12,32,54,87,104,147,288,852,D])),cases={name:float(v) for name,v in bounds.items()})

def conditional(n,k,beta,alpha):
    h=(beta-delta)/2; L=1//(alpha-beta)+1
    assert delta<beta<alpha and Q(1,L)+beta<alpha
    ep=8*n*h/(2*k-1)*(2*(n*h)**2)**(-k)
    assert ep*(L**18+18)<1
    return dict(n=n,k=k,D=k*(n-1),alpha=str(alpha),beta=str(beta),L=L,h=str(h),epsilon=float(ep),packing=float(Q(1,L**18)),ratio=float((1-18*ep)/L**18/ep))

if __name__=='__main__':
    result={'independent_rank10':cert(12900,3,Q(63,1000000))}
    # Floating point only for discovery; chosen parameters independently checked above.
    import math
    alpha=Q(1,15); best=None; count=0
    for i in range(550,662):
        beta=Q(i,10000); h=float((beta-delta)/2); L=1//(alpha-beta)+1
        for n in range(100,1601):
            x=n*h
            if 2*x*x<=1: continue
            for k in range(10,111):
                if math.log(8*x/(2*k-1))-k*math.log(2*x*x)+math.log(L**18+18)<0:
                    count+=1
                    tup=(k*(n-1),n,k,beta)
                    if best is None or tup<best:best=tup
                    break
    D,n,k,beta=best
    result['conditional_rank14']=conditional(n,k,beta,alpha)
    result['conditional_rank14']['passing_discovery_candidates']=count
    result['scope']='Independent rank ten compression; rank fourteen conditional on H14. Neither proves LRC19.'
    print(json.dumps(result,indent=2))
