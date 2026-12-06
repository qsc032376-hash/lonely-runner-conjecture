from fractions import Fraction as F
from itertools import product
from math import gcd,prod
import json,sys
P=23
# All 11 folded classes must occur. Normalize the doubled class to 1.
base=(1,1,*range(2,12))

def run(beta,max_k=5,max_parents=20000):
    assert 1<P*beta<2
    parents={base}; rows=[]
    for k in range(1,max_k+1):
        if len(parents)>max_parents:
            rows.append(dict(k=k,status='UNKNOWN',reason='parent cap',parents=len(parents)));break
        old=P*2**(k-1); M=2*old
        pts=list(range(1,M//2+1,2));full=(1<<len(pts))-1
        masks=[]
        for u in range(M):
            masks.append(sum(1<<i for i,a in enumerate(pts) if beta.denominator*min(a*u%M,(-a*u)%M)<beta.numerator*M))
        mod2=2**k
        units=[x for x in range(1,M,P) if x%2]
        def canon(v):
            assert any(x%2 for x in v)
            opts=[]
            for a in units:
                w=[a*x%M for x in v]; w[:2]=sorted(w[:2]);opts.append(tuple(w))
            return min(opts)
        children=set();nodes=raw=0
        for par in sorted(parents):
            opts=[(u,u+old) for u in par]
            suffix=[0]*13
            for i in range(11,-1,-1):suffix[i]=suffix[i+1]|masks[opts[i][0]]|masks[opts[i][1]]
            def dfs(i,covered,v):
                nonlocal nodes,raw
                nodes+=1
                if covered|suffix[i]!=full:return
                if i==12:
                    if any(x%2 for x in v):
                        raw+=1;children.add(canon(v))
                    return
                for x in opts[i]:dfs(i+1,covered|masks[x],v+(x,))
            dfs(0,0,())
        row=dict(k=k,modulus=M,parents=len(parents),nodes=nodes,raw=raw,canonical=len(children),status='UNSAT' if not children else 'SAT')
        row['even_counts']=sorted({sum(x%2==0 for x in v) for v in children});rows.append(row);print(str(beta),row,file=sys.stderr,flush=True)
        parents=children
        if not parents:break
    return dict(beta=str(beta),rows=rows,remaining_examples=[list(v) for v in sorted(parents)[:10]])
print(json.dumps([run(F(13,250),3,20000),run(F(1,19),3,20000)],indent=2))
