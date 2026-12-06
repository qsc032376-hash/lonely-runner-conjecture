import verify as V
from fractions import Fraction as F
from math import lcm,gcd
import json
from pathlib import Path
P=Path(__file__).resolve().parent
S={1};first={1:0};rows=[]
CAP=200000
for m in range(1,10):
    raw={e*l for e in S for l in V.O[m] if V.D%(e*l)==0 and e*l in V.first and V.first[e*l]<=m}-S
    good=set();unsat=unknown=nodes=0;witnesses={}
    for d in sorted(raw):
        ds=[e for e in V.divs if e>1 and e<=d and d%e==0]
        L=[l for l in ds if d//l in S]
        L.sort(key=lambda l:(-V.weight(m,l),l))
        n=len(L);n0=0
        if not L:unsat+=1;continue
        R=[[l//gcd(l,d//e) for l in L] for e in ds]
        W=[];minc=[];mx=[];inside=[]
        for e,rr in zip(ds,R):
            k0=m if e==d else first.get(e,m)
            minc.append(k0)
            w={k:[V.weight(k,l) if l>1 else F(0) for l in rr] for k in range(k0,m+1)}
            W.append(w);a={}
            for k,v in w.items():
                suffix=[F(-1)]*(n+1)
                for j in range(n-1,-1,-1):suffix[j]=max(suffix[j+1],v[j] if rr[j]>1 else F(-1))
                a[k]=suffix
            mx.append(a)
            z=[False]*(n+1)
            for j in range(n-1,-1,-1):z[j]=z[j+1] or rr[j]==1
            inside.append(z)
        class Limit(Exception):pass
        def rec(chosen,start,r):
            global n0
            n0+=1
            if n0>CAP:raise Limit
            for i,rr in enumerate(R):
                c=sum(rr[j]>1 for j in chosen)
                ok=False
                for k in range(max(minc[i],c),min(m,c+r)+1):
                    add=k-c
                    if add and mx[i][k][start]<0:continue
                    if r>add and not inside[i][start]:continue
                    z=sum(W[i][k][j] for j in chosen)
                    if add:z+=add*mx[i][k][start]
                    if z>=1:ok=True;break
                if not ok:return None
            if r==0:
                v=[L[j] for j in chosen]
                assert lcm(*v)==d
                return v
            for j in range(start,n):
                out=rec(chosen+(j,),j,r-1)
                if out is not None:return out
            return None
        try:
            ans=rec((),0,m)
            if ans is None:unsat+=1
            else:good.add(d);witnesses[d]=ans
        except Limit:unknown+=1;good.add(d)
        nodes+=n0
    for d in good:first[d]=m
    S|=good
    row=dict(m=m,aligned_at_least=12-m,tested=len(raw),unsat=unsat,unknown=unknown,sat_relaxations=len(witnesses),cumulative=len(S),maximum=max(S),nodes=nodes,witnesses=witnesses)
    rows.append(row);print({k:v for k,v in row.items() if k!='witnesses'},flush=True)
(P/'joint-results.json').write_text(json.dumps(dict(rows=rows,allowed_divisors=sorted(S),maximum=max(S),cap=CAP),indent=2)+'\n')
