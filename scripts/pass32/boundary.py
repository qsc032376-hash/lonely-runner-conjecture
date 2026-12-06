from math import gcd
from functools import lru_cache
import json,sys
# 19-track beta=1/19. For d=19*p absent, reserve one multiple of 19.
# Unit speed strictly blocks; p-multiples have only boundary events on unit times.
# Any unblocked point must have >=2 active boundary speeds. All p-multiple
# boundary masks are equal or disjoint, so a mask costs two coordinates.
def test(p,cap=300000):
    d=19*p; U=[a for a in range(1,d//2+1) if gcd(a,d)==1]; H=len(U); full=(1<<H)-1
    unit=[sum(1<<i for i,a in enumerate(U) if min(a*u%d,(-a*u)%d)<p) for u in U]
    bound=list({sum(1<<i for i,a in enumerate(U) if min(a*p*u%d,(-a*p*u)%d)==p) for u in range(1,10)})
    assert len(bound)==9 and all(m.bit_count()==p-1 for m in unit+bound)
    assert sum(m.bit_count() for m in bound)==H and all(not(a&b) for i,a in enumerate(bound) for b in bound[i+1:])
    masks=[(m,1) for m in unit]+[(m,2) for m in sorted(bound)]
    adj=[[x for x in masks if x[0]>>i&1] for i in range(H)]
    nodes=0
    class Limit(Exception):pass
    @lru_cache(None)
    def rec(left,r,used):
        nonlocal nodes
        nodes+=1
        if nodes>cap:raise Limit
        if not left:return r>=0 and (used or r>=1)
        if r<=0 or left.bit_count()>r*(p-1):return False
        opts=None;t=left
        while t:
            b=t&-t;t^=b
            now={(m&left,c) for m,c in adj[b.bit_length()-1] if c<=r and (left&~m).bit_count()<=(r-c)*(p-1)}
            if not now:return False
            if opts is None or len(now)<len(opts):opts=now
            if len(opts)==1:break
        for m,c in sorted(opts,key=lambda x:(-x[0].bit_count(),x[1],x[0])):
            if rec(left&~m,r-c,used or c==2):return True
        return False
    # At least one unit speed must be present: only 5 cost-two masks fit,
    # while nine disjoint boundary masks are required without units.
    try:sat=rec(full&~unit[0],10,False)
    except Limit:return dict(p=p,d=d,status='UNKNOWN',nodes=nodes,cap=cap)
    return dict(p=p,d=d,status='SAT' if sat else 'UNSAT',nodes=nodes,cap=cap)
if __name__=='__main__':
    rows=[]
    for p in [2,3,5,7,11,13,17]:
        # p=2 folded unit times has H=9; formula still correct.
        r=test(p);rows.append(r);print(r,file=sys.stderr,flush=True)
    print(json.dumps(rows,indent=2))
