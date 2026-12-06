from fractions import Fraction as F
from math import gcd, isqrt, lcm, log
from functools import lru_cache
import json,sys

def countgate(d,beta,forced,cap=10000):
    div=[g for g in range(1,d+1) if d%g==0]; gs=div[:-1]; es=div[1:]
    req=[f for f in forced if d%f==0 and f!=d]
    req=sorted(f for f in req if not any(h!=f and h%f==0 for h in req))
    U={e:[a for a in range(1,e) if gcd(a,e)==1] for e in es}
    need=[len(U[e]) for e in es]+[1]*len(req)
    vec=[]
    for g in gs:
        v=[sum(beta.denominator*min(a*g%e,(-a*g)%e)<=beta.numerator*e for a in U[e]) for e in es]
        v += [int(g%f==0) for f in req];vec.append(v)
    primes=[p for p in es if all(p%q for q in range(2,isqrt(p)+1))]
    need += [2]*len(primes)
    for g,v in zip(gs,vec):v.extend(int(g%p!=0) for p in primes)
    vec=[v for i,v in enumerate(vec) if not any(i!=j and all(a<=b for a,b in zip(v,w)) and (v!=w or j<i) for j,w in enumerate(vec))]
    adj=[[i for i,v in enumerate(vec) if v[j]] for j in range(len(need))]
    maxs=[max((v[j] for v in vec),default=0) for j in range(len(need))]
    nodes=0
    class Limit(Exception):pass
    @lru_cache(None)
    def rec(left,r):
        nonlocal nodes
        nodes+=1
        if nodes>cap:raise Limit
        if not any(left):return True
        if not r or any(x>r*m for x,m in zip(left,maxs)):return False
        j=min((j for j,x in enumerate(left) if x),key=lambda j:len(adj[j]))
        for i in adj[j]:
            if rec(tuple(max(0,a-b) for a,b in zip(left,vec[i])),r-1):return True
        return False
    try:sat=rec(tuple(need),12)
    except Limit:return 'UNKNOWN',nodes
    return ('SAT' if sat else 'UNSAT'),nodes

if __name__=='__main__':
    old=json.load(open('base.json'));out={}
    for t,beta in [('19',F(1,19)),('20',F(13,250))]:
        forced=set(range(2,19))|set(old[t]['mandatory_primes'])|set(old[t]['forced_composites'])
        rows=[]
        for d in range(19,601):
            if d in forced:continue
            if not any(d%f==0 for f in forced):continue
            status,nodes=countgate(d,beta,forced)
            rows.append((d,status,nodes))
            if status=='UNSAT':
                forced.add(d);print(t,d,status,nodes,flush=True,file=sys.stderr)
        out[t]={'new': [d for d,s,n in rows if s=='UNSAT'],'unknown':[d for d,s,n in rows if s=='UNKNOWN'],'rows':rows,'product_divisor':str(lcm(*forced)),'log_lower':log(lcm(*forced))}
    print(json.dumps(out,indent=2))
