from fractions import Fraction as F
from math import gcd,prod
from itertools import combinations
import json
P0=[2,3,5,7,11,13,17,23,29,31,37,53,71,73,83,89,103,113,131]
NEW=[127,137,149,151,167]

def unit_gate(d,K,budget,limit=150000):
    assert K>0 and budget>0
    U=[a for a in range(1,d//2+1) if gcd(a,d)==1]
    H=len(U);full=(1<<H)-1
    masks=[]
    for u in U:
        mask=sum(1<<i for i,a in enumerate(U) if min(a*u%d,(-a*u)%d)<=K)
        assert mask.bit_count()==K
        masks.append(mask)
    if budget*K<H:return dict(status='UNSAT',nodes=0,reason='cardinality',H=H)
    adj=[[m for m in masks if m>>i&1] for i in range(H)]
    memo=set();nodes=0
    class Limit(Exception):pass
    def rec(left,r):
        nonlocal nodes
        nodes+=1
        if nodes>limit:raise Limit
        if not left:return ()
        n=left.bit_count()
        if r==0 or n>r*K:return None
        key=(left,r)
        if key in memo:return None
        need=n-(r-1)*K;t=left;opts=None
        if n>r*(K-1) and sum(m&left==m for m in masks)<n-r*(K-1):return None
        while t:
            bit=t&-t;t^=bit
            cand={m&left for m in adj[bit.bit_length()-1] if (m&left).bit_count()>=need}
            if not cand:memo.add(key);return None
            if opts is None or len(cand)<len(opts):opts=cand
            if len(opts)==1:break
        for m in sorted(opts,key=lambda m:(-m.bit_count(),m)):
            ans=rec(left&~m,r-1)
            if ans is not None:return (m,)+ans
        memo.add(key);return None
    try:ans=rec(full&~masks[0],budget-1)
    except Limit:return dict(status='UNKNOWN',nodes=nodes,H=H)
    if ans is None:return dict(status='UNSAT',nodes=nodes,H=H)
    chosen=[U[0]];left=full&~masks[0]
    for m in ans:
        chosen.append(next(u for u,z in zip(U,masks) if z&left==m));left&=~m
    assert not left and len(chosen)<=budget
    assert all(any(min(a*u%d,(-a*u)%d)<=K for u in chosen) for a in U)
    return dict(status='SAT',nodes=nodes,H=H,witness=chosen)

rows={}
for tag,beta,ps in [('19',F(1,19),P0+NEW),('20',F(13,250),P0+NEW+[19,173,191])]:
    tests=[];forced=set(range(2,19))|set(ps)
    # If d=p*q (distinct mandatory primes) is absent, at least two nonunit speeds.
    # With K<min(p,q) they cannot block a unit time. At most ten unit speeds.
    for p,q in combinations(sorted(ps),2):
        d=p*q;K=(beta*d).__floor__() if tag=='19' else (beta*d).__ceil__()-1
        if not 0<K<min(p,q):continue
        res=unit_gate(d,K,10)
        tests.append(dict(d=d,p=p,q=q,K=K,budget=10,**res))
        if res['status']=='UNSAT':forced.add(d)
    # If p^(k-1) is already forced but p^k is absent, at least one nonunit speed.
    for p in sorted(ps):
        d=p*p
        while d//p in forced:
            K=(beta*d).__floor__() if tag=='19' else (beta*d).__ceil__()-1
            if not 0<K<p:break
            res=unit_gate(d,K,11)
            tests.append(dict(d=d,p=p,K=K,budget=11,**res))
            if res['status']=='UNSAT':forced.add(d)
            d*=p
    rows[tag]=dict(tests=tests,forced_composites=sorted(d for d in forced if d>=19 and d not in ps))
    print(tag,[(r['d'],r['status'],r['nodes']) for r in tests],flush=True,file=__import__('sys').stderr)
print(json.dumps(rows,indent=2))
