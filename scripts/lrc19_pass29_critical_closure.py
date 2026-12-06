#!/usr/bin/env python3
"""Exact finite closure of the LRC19 critical rank-one branch (prior lemmas required)."""
from itertools import product
from collections import defaultdict,Counter
from math import gcd,lcm,prod
import json
P=19
Q0=(2,3,4,8,9,16)

def catalogue(q,r):
    A=[a for a in range(q) if P*min(a%r,(-a)%r)>r]
    masks=defaultdict(set)
    for z in range(1,q):
        for k in range(1,P):
            if (z,k)>((-z)%q,P-k):continue
            mask=0
            for i,a in enumerate(A):
                B=[j for j in range(P) if min((P*z*a+k*j*q)%(P*q),(-P*z*a-k*j*q)%(P*q))<q]
                if len(B)!=2 or any(j in (0,1,18) for j in B):break
                for j in B:mask|=1<<(16*i+j-2)
            else:masks[mask].add((z,k))
    adj=[[] for _ in range(16*len(A))]
    for m in sorted(masks):
        for j in range(len(adj)):
            if m>>j&1:adj[j].append(m)
    types=[]
    def dfs(left,chosen):
        if not left:
            for zs in product(*(sorted(masks[m]) for m in chosen)):
                if lcm(r,*(q//gcd(q,z) for z,k in zs))==q:types.append(zs)
            return
        j=(left&-left).bit_length()-1
        for m in adj[j]:
            if m&left==m:dfs(left^m,chosen+[m])
    dfs((1<<len(adj))-1,[])
    return types

def masks_for(q,r,zs,p,allowed):
    M=P*q*p
    pts=[]
    for a in range(q):
        for j in range(P):
            for k in range(1,p):
                v=(a*P*p+j*q*p+k*P*q)%M
                if M//gcd(v,M) not in allowed and v<=M//2:pts.append((a,j,k))
    base=[(0,1),(0,-1),(q//r,0),*zs]
    masks=[]
    for z,k in base:
        row=[]
        for x in range(p):
            mask=0
            for i,(a,j,l) in enumerate(pts):
                v=(P*p*z*a+q*p*k*j+P*q*l*x)%M
                if P*min(v,M-v)<M:mask|=1<<i
            row.append(mask)
        masks.append(row)
    return masks,len(pts)

def search(masks,n,p):
    # A covering assignment must pick one residue per coordinate.
    # At each state choose an uncovered point, assign any unused
    # coordinate/residue that covers it. Failure explores all possibilities.
    adj=[[] for _ in range(n)]
    for i,row in enumerate(masks):
        for x,m in enumerate(row):
            while m:
                bit=m&-m;m^=bit;adj[bit.bit_length()-1].append((i,x))
    order=sorted(range(n),key=lambda i:len(adj[i]));memo=set();nodes=0
    def dfs(left,unused):
        nonlocal nodes
        nodes+=1
        if not left:return ()
        if not unused:return None
        key=(left,unused)
        if key in memo:return None
        best=None;checked=0
        for j in order:
            if not (left>>j)&1:continue
            opts=[(i,x) for i,x in adj[j] if (unused>>i)&1]
            if not opts:memo.add(key);return None
            if best is None or len(opts)<len(best):best=opts
            checked+=1
            if len(best)==1 or checked==20:break
        best.sort(key=lambda ix:-(left&masks[ix[0]][ix[1]]).bit_count())
        for i,x in best:
            v=dfs(left&~masks[i][x],unused^(1<<i))
            if v is not None:return ((i,x),)+v
        memo.add(key);return None
    full=(1<<n)-1
    # Primitivity implies at least one residue nonzero. Normalize the first
    # nonzero to 1 by the symmetry of all p-shifts. Earlier residues are zero.
    # Also independently test all-zero as a harmless relaxation.
    for first in range(12):
        rem=full;unused=(1<<11)-1;fixed=[]
        for i in range(min(first,11)):
            rem&=~masks[i][0];unused^=1<<i;fixed.append((i,0))
        if first<11:
            rem&=~masks[first][1];unused^=1<<first;fixed.append((first,1))
        v=dfs(rem,unused)
        if v is not None:
            ans=[0]*11
            for i,x in fixed+list(v):ans[i]=x
            cover=0
            for i,x in enumerate(ans):cover|=masks[i][x]
            assert cover==full
            return dict(status='SAT',nodes=nodes,witness=ans)
    return dict(status='UNSAT',nodes=nodes)

def q3_count(zs):
    # all strict blockers at t*=a/3 +/-1/19 shifted by j/5.
    M=57
    out=[]
    for a in (1,2):
        for j in (-1,1):
            phases=[(3*j)%M,(-3*j)%M,(19*a)%M]+[(19*z*a+3*k*j)%M for z,k in zs]
            assert all(min(x,M-x)>=3 for x in phases)
            out.append(sum(sum(min((5*x+l*M)%(5*M),(-5*x-l*M)%(5*M))<15 for l in range(5)) for x in phases))
    return out

def lift27(zs):
    base=[(0,1),(0,-1),(3,0),*zs];M=27*P
    allowed={P*q for q in Q0 if q!=3}
    points=[(a,j) for a in range(27) for j in range(P) if (a*P+j*27)%M<=M//2 and M//gcd((a*P+j*27)%M,M) not in allowed]
    full=(1<<len(points))-1;masks=[]
    for x,k in base:
        row=[]
        for y in range(x,x+27,9):
            mask=0
            for i,(a,j) in enumerate(points):
                v=(P*y*a+27*k*j)%M
                if P*min(v,M-v)<M:mask|=1<<i
            row.append(mask)
        masks.append(row)
    count=0
    for lift in product(range(3),repeat=11):
        union=0
        for i,l in enumerate(lift):union|=masks[i][l]
        if union==full:count+=1
    return dict(modulus=M,points=len(points),lifts_tested=3**11,survivors=count)

rows=[];cats={q:catalogue(q,2 if q%2==0 else 3) for q in Q0}
assert [len(cats[q]) for q in Q0]==[1,1,33,28,1,1]
counts=q3_count(cats[3][0]);assert max(counts)<4
for q in (2,4,8,16):
    tests=[]
    for zs in cats[q]:
        masks,n=masks_for(q,2,zs,3,{P*x for x in Q0 if x!=3})
        tests.append(dict(points=n,**search(masks,n,3)))
    rows.append(dict(q=q,types=len(tests),counts=dict(Counter(x['status'] for x in tests)),nodes=sum(x['nodes'] for x in tests),tests=tests))
last=lift27(cats[9][0]);assert last['survivors']==0
assert all(r['counts']=={'UNSAT':r['types']} for r in rows)
print(json.dumps(dict(catalogue_counts={q:len(cats[q]) for q in Q0},q3_mod5_total_blocker_counts=counts,mod3_rows=rows,q9_mod27=last,total_types=sum(map(len,cats.values())),status='PASS'),indent=2))
