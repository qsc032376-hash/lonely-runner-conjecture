#!/usr/bin/env python3
from fractions import Fraction as Q
from math import gcd,isqrt,comb,prod,log
import json
N=18; delta=Q(1,19); q=2*delta; T=Q(1,125)
# Fourier tail bound: |P(u,m)-q^2|<=1/(3*u*m).
lim=(Q(1,3)/(q*q-T)).__floor__()
assert q*q-Q(1,3*(lim+1))>T
# exact trapezoidal overlap for reduced frequencies u<m
# scaled interval radii m*delta and u*delta, center separations integer
# no wrap overlap ambiguity since sum radii < u*m/2.
def overlap(u,m):
    a=u*delta; b=m*delta
    assert a+b<Q(u*m,2)
    return (2*a+2*sum(min(2*a,max(Q(0),a+b-j)) for j in range(1,(a+b).__floor__()+1)))/(u*m)
pairs=[(u,m,overlap(u,m)) for m in range(2,lim+1) for u in range(1,min(m,lim//m+1)) if gcd(u,m)==1]
bad=sorted(Q(m,u) for u,m,p in pairs if p<T)
assert len(bad)==len(set(bad))
minpair=min(p for u,m,p in pairs)
assert minpair==Q(1,171)
assert all(y/x not in bad for i,x in enumerate(bad) for y in bad[i+1:])
# graph of overlaps >=T has at most 2 components (three components -> bad-ratio triangle)
forest=8*T+minpair
beta=Q(52805,1000000); b=2*beta
assert beta>delta and 9*b<1
rank1=1-10*b+forest
rank2=1-11*b+Q(29,2)*b*b
def bonf(m,t):return sum((-1)**j*comb(m,j)*b**j for j in range(t+1))
core_cases=[rank1,rank2]+[bonf(d+9,3 if d<5 else 5) for d in range(3,10)]
assert min(core_cases)>0
# Positive Fourier Chebyshev kernel K=T_d(a cos pi*x)^2.
# a=1/cosupper; exact lower bound for normalization by right endpoint rectangles.
S=10**14; CELLS=32
PI_LO=Q(157,50); PI_HI=Q(22,7)
def lambda_cells(h):
    cosupper=1-PI_LO**2*h*h/2+PI_HI**4*h**4/24
    assert 0<cosupper<1
    a=1/cosupper
    ls=[]
    for i in range(1,CELLS+1):
        x=h*i/CELLS
        y=a*(1-PI_HI**2*x*x/2)
        if y<=1: continue
        s=(y*y-1)*S*S
        # lambda <= y+sqrt(y^2-1), with directed rounding
        l=(y*S).__floor__()+isqrt(s.__floor__())
        assert l>=S
        ls.append(l)
    return ls

def power_lower(l,e):
    v=S
    while e:
        if e&1:v=v*l//S
        e//=2
        if e:l=l*l//S
    return v

def mass_lower(h,d,ls):
    # T_d(y)^2 >= lambda^(2d)/4. All operations rounded down.
    return h*sum(power_lower(l,2*d) for l in ls)/(2*CELLS*S)

def cert(h):
    ls=lambda_cells(h)
    lo,hi=0,1
    while mass_lower(h,hi,ls)<=N:hi*=2
    while lo+1<hi:
        mid=(lo+hi)//2
        if mass_lower(h,mid,ls)>N:hi=mid
        else:lo=mid
    mass=mass_lower(h,hi,ls)
    assert mass>N and mass_lower(h,hi-1,ls)<=N
    return dict(D=hi,h=str(h),mass_lower=str(mass),mass_lower_approx=float(mass),previous_degree_lower_approx=float(mass_lower(h,hi-1,ls)),cells_used=len(ls))
rows={str(r):cert(Q(1,r+1)-delta) for r in range(10,18)}
ind=cert(beta-delta)
profile=[9,12,32,54,72,72,72,72,72,72,96,124,168,236,352,600,1385]
# use all previous unconditional/conditional bounds where valid, and monotonicity
for i in range(9,17):profile[i]=min(profile[i],rows[str(i+1)]['D'])
for i in range(15,-1,-1):profile[i]=min(profile[i],profile[i+1])
R=prod(profile); P=18**144*R**18
result=dict(pair_product_cutoff=lim,pairs_checked=len(pairs),bad_ratios=[str(x) for x in bad],ratio_triangle_checks=comb(len(bad),2),min_pair_overlap=str(minpair),forest_overlap=str(forest),beta=str(beta),rank1_core_lower=str(rank1),rank2_core_lower=str(rank2),other_core_lower_approx=[float(x) for x in core_cases[2:]],independent_rank10=ind,conditional=rows,H17_profile=profile,H17_speed_bound=str(isqrt(17**17*R*R)),H17_product_bound=str(P),H17_log_product_upper_approx=log(P))
print(json.dumps(result,indent=2))
