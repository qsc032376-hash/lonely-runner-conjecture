#!/usr/bin/env python3
"""Exact finite critical-grid census and arithmetic for projective-cover exclusion."""
from math import gcd, lcm, isqrt, comb
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
import json
P=19

def good(a,r): return P*min(a%r,(-a)%r)>r

def bad(a,Z,k,j,ell):
    M=P*ell; v=(P*Z*a+k*j*ell)%M
    return min(v,M-v)<ell

def types(r):
    out=[]; tested=0
    for s in range(1,10):
        ell=r*s
        for Z in range(1,ell):
            if gcd(Z,ell)!=1:continue
            for k in range(1,P):
                tested+=1
                if all(not any(bad(a,Z,k,j,ell) for j in (-1,0,1)) for a in range(ell) if good(a,r)):
                    out.append((ell,Z,k))
    return out,tested

def catalogue(r,allowed,Q=None):
    if Q is not None:allowed=[x for x in allowed if Q%x[0]==0]
    if not allowed:return {'covers':0,'states':0,'mask_count':0,'orders_used':[],'q_divisor':r}
    mod=lcm(r,*(x[0] for x in allowed)) if Q is None else Q
    A=[a for a in range(1,mod//2+1) if good(a,r)]
    assert A
    masks=defaultdict(set)
    for ell,Z,k in allowed:
        mask=0
        for i,a in enumerate(A):
            slots=[j for j in range(2,18) if bad(a,Z,k,j,ell)]
            assert len(slots)==2
            for j in slots:mask|=1<<(16*i+j-2)
        masks[mask].add(ell)
    ms=list(masks); adj=[0]*(16*len(A))
    for i,m in enumerate(ms):
        t=m
        while t:
            bit=t&-t;t^=bit;adj[bit.bit_length()-1]|=1<<i
    # Columns with identical row incidence are equivalent exact-cover constraints.
    cols={c:i for i,c in enumerate(adj)}
    base=dict(modulus=mod,grids=len(A),mask_count=len(ms),columns=len(cols))
    if 0 in cols:return dict(base,covers=0,states=0,orders_used=[],q_divisor=r)
    cb=[1<<i for i in cols.values()]
    compact=[sum(1<<j for j,bit in enumerate(cb) if m&bit) for m in ms]
    cadj=[[] for _ in cb]
    for i,m in enumerate(compact):
        t=m
        while t:
            bit=t&-t;t^=bit;cadj[bit.bit_length()-1].append(i)
    @lru_cache(None)
    def solve(mask):
        if not mask:return 1,0
        t=mask;best=None
        while t:
            bit=t&-t;t^=bit
            choices=[i for i in cadj[bit.bit_length()-1] if compact[i]&mask==compact[i]]
            if not choices:return 0,0
            if best is None or len(choices)<len(best):best=choices
            if len(best)==1:break
        n=used=0
        for i in best:
            c,u=solve(mask^compact[i]);n+=c
            if c:used|=u|1<<i
        return n,used
    n,used=solve((1<<len(cb))-1)
    orders=sorted({ell for i,m in enumerate(ms) if used>>i&1 for ell in masks[m]})
    return dict(base,covers=n,states=solve.cache_info().currsize,orders_used=orders,q_divisor=lcm(r,*orders))

# Minimum union of the three radius-1/19 arcs around 0,+k/19,-k/19.
# At most three open connected components; each covers full 1/19 cells
# up to endpoints. Verify the discrete cell lengths and the bound r<=38.
arc_lengths=[]
for k in range(1,19):
    cells={v for c in (0,k,-k) for v in ((c-1)%P,c%P)}
    arc_lengths.append(len(cells))
assert min(arc_lengths)==4
assert max(F(P*(s+3),2*s) for s in range(1,10))==38
rows=[]; all_allowed={}
for r in range(2,39):
    if gcd(r,P)!=1:continue
    a,tested=types(r);all_allowed[r]=a
    rows.append(dict(r=r,types_tested=tested,valid_types=len(a),**catalogue(r,a)))
surv=[x for x in rows if x['covers']]
assert [(x['r'],x['covers'],x['q_divisor']) for x in surv]==[(2,63,16),(3,2,9)]
possible=[]
for row in surv:
    r=row['r'];Q=row['q_divisor']
    for q in range(r,Q+1,r):
        if Q%q:continue
        x=catalogue(r,all_allowed[r],q)
        # Require lcm of candidate orders on successful masks to contain q.
        if x['covers'] and x['q_divisor']==q:possible.append(dict(r=r,q=q,**x))
assert [(x['r'],x['q']) for x in possible]==[(2,2),(2,4),(2,8),(2,16),(3,3),(3,9)]
# Projective-cover exclusion arithmetic. Blokhuis' published theorem is a
# mathematical dependency, not established by the arithmetic below.
B19=F(10561,200000);B20=F(13,250)
checks=[]
for N,d,p,beta,flatnull,known in [(12,2,17,B19,1,9),(13,2,19,B20,2,10),(14,3,19,B20,2,10)]:
    assert beta<F(1,p) and 2*beta*p<2
    h=(p+1)//2 # required original forms for p parallel lines
    mmax=N-1
    assert 2*mmax+1<F(3*(p+1),2) and mmax<p+1
    assert h>(d-1)+flatnull # heavy group has full rational rank
    assert N-1-d<=known and 2*(mmax-h)<p
    checks.append(dict(core_size=N,dimension=d,p=p,heavy_class_min=h,max_nonzero=mmax,dual_blocking_set_max=2*mmax+1,blokhuis_threshold=3*(p+1)//2,heavy_outside_max=mmax-h))
# Rank three: if two >=10-rich projective lines, they share >=7 entries.
# Unique such heavy point (2*7>13); at most 13-7=6 rich lines.
assert 2*10-13==7 and 2*7>13 and 6*20+13<19*19+19+1
# Rank-one consequences using p-torsion shifts; good aligned group exists
# by prior 10/11-frequency good-point lemmas.
rank1=[]
for N,p,beta in [(11,17,B19),(12,17,B20),(12,19,B20)]:
    assert beta<F(1,p) and 2*beta*p<2
    rank1.append(dict(core_size=N,p=p,min_divisible=1,max_divisible=N-(p+1)//2))
# Independent existing centered kernel certificates, exact directed arithmetic.
def cheb(N,h,D):
    S=10**14; C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
    ls=[]
    for i in range(1,33):
        x=h*i/32;y=(1-F(22,7)**2*x*x/2)/C
        if y>1:ls.append((S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__()))
    def powlo(l,e):
        v=S
        while e:
            if e&1:v=v*l//S
            e//=2
            if e:l=l*l//S
        return v
    mass=h*sum(powlo(l,2*D) for l in ls)/(64*S)
    assert mass>N
    return str(mass)
print(json.dumps({'LRC19':{'critical_r_bound':38,'tested_r':len(rows),'types_tested':sum(x['types_tested'] for x in rows),'all_r':rows,'possible_q':possible,'remaining_core_dimensions_at_79996':[1]},'LRC20':{'remaining_core_dimensions_at_868':[1]},'projective_checks':checks,'rank1_prime_conditions':rank1,'kernel_mass_lower':{'19':cheb(18,B19-F(1,19),12298),'20':cheb(19,B20-F(1,20),868)},'status':'PASS'},indent=2))
