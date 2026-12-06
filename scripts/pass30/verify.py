from fractions import Fraction as F
from math import isqrt,prod
import json

def alpha(m):
    if m<=6:return F(1,m+1)
    return {7:F(1,11),8:F(1,13),9:F(1,17),10:F(1,17),11:F(1,19)}[m]

def cheb(N,h):
    S=10**14; C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
    assert 0<C<1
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
    def mass(d):return h*sum(powlo(l,2*d) for l in ls)/(64*S)
    lo,hi=0,1
    while mass(hi)<=N:hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if mass(mid)>N:hi=mid
        else:lo=mid
    assert mass(hi)>N
    return hi,str(mass(hi))

profiles=[]
for denom in (10**3,10**4,10**5,10**6,10**7,10**8):
    beta=F(1,19)+F(1,denom)
    rows=[cheb(11,alpha(m)-beta) for m in range(1,11)]
    B=10**5*prod(D for D,Z in rows); h=min(beta-F(1,19),F(1,38*B))
    n=(1/h).__ceil__(); k=1
    while 72*n>=2**k:k+=1
    profiles.append(dict(beta=str(beta),degrees=[D for D,Z in rows],masses=[Z for D,Z in rows],B=B,n=n,k=k,D=k*(n-1)))
best=min(profiles,key=lambda x:x['D'])
assert best['D']<1487056238680319999929
beta20=F(13,250)
rows20=[cheb(12,alpha(m)-beta20) for m in range(1,12)]
P=prod(D for D,Z in rows20); B20=isqrt(11**11*P*P)

def gate(p,beta,limit=15000):
    H=(p-1)//2; K=(beta*p).__ceil__()-1
    full=(1<<H)-1
    if K==0:return dict(p=p,K=K,status='UNSAT',nodes=0,reason='no nonzero bad residues')
    if 12*K<H:return dict(p=p,K=K,status='UNSAT',nodes=0,reason='cardinality')
    masks=[]
    for u in range(1,H+1):
        mask=0;inv=pow(u,-1,p)
        for z in range(1,K+1):
            x=z*inv%p;mask|=1<<(min(x,p-x)-1)
        assert mask.bit_count()==K
        masks.append(mask)
    adj=[[m for m in masks if m>>i&1] for i in range(H)]
    memo=set();nodes=0
    class Limit(Exception):pass
    def rec(left,r):
        nonlocal nodes
        nodes+=1
        if nodes>limit:raise Limit
        if not left:return ()
        if r==0 or left.bit_count()>r*K:return None
        key=(left,r)
        if key in memo:return None
        opts=None; t=left
        while t:
            bit=t&-t;t^=bit
            cand=list({m&left for m in adj[bit.bit_length()-1]})
            need=left.bit_count()-(r-1)*K
            cand=[m for m in cand if m.bit_count()>=need]
            if not cand: memo.add(key);return None
            if opts is None or len(cand)<len(opts):opts=cand
            if len(opts)==1:break
        for m in sorted(opts,key=lambda m:(-m.bit_count(),m)):
            out=rec(left&~m,r-1)
            if out is not None:return (m,)+out
        memo.add(key);return None
    try:
        v=rec(full&~masks[0],11)
    except Limit:return dict(p=p,K=K,status='UNKNOWN',nodes=nodes)
    if v is None:return dict(p=p,K=K,status='UNSAT',nodes=nodes)
    used=[1];left=full&~masks[0]
    for m in v:
        u=next(i+1 for i,x in enumerate(masks) if x&left==m)
        used.append(u);left&=~m
    assert not left and len(used)<=12
    assert all(any(min(a*u%p,(-a*u)%p)<=K for u in used) for a in range(1,p))
    return dict(p=p,K=K,status='SAT',nodes=nodes,witness=used)

beta19=F(1,19)
primes=[p for p in range(2,151) if all(p%d for d in range(2,isqrt(p)+1))]
gates={}
for tag,beta in [('20',beta20),('19',beta19)]:
    rs=[]
    for p in primes:
        if tag=='19' and p==19:continue
        rs.append(gate(p,beta))
    gates[tag]=rs
    print(tag,[(x['p'],x['status'],x['nodes']) for x in rs],flush=True,file=__import__('sys').stderr)
gaps=[]
for m in range(3,12):
    k=12-m;b=2*beta20;h=alpha(m)-beta20
    R=k*b*(1-b)/(2*h*(1-k*b))
    assert h>0 and 1-k*b>0
    gaps.append(dict(m=m,alpha=str(alpha(m)),ratio=str(R),approx=float(R)))
print(json.dumps(dict(improved_11_speed_profiles=profiles,best=best,LRC20_12_speed=dict(degrees=[D for D,Z in rows20],masses=[Z for D,Z in rows20],primitive_max=B20),prime_gates=gates,gap_bounds=gaps,status='PASS'),indent=2))
