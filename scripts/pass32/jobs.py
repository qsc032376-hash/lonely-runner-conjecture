from fractions import Fraction as F
import json,subprocess,sys
from math import lcm,log
old=json.load(open('base.json')); scan=json.load(open('scan.json'))
out={}
for t,beta in [('20',F(13,250)),('19',F(1,19))]:
    forced=set(range(2,19))|set(old[t]['mandatory_primes'])|set(old[t]['forced_composites'])|set(scan[t]['new']);rows=[]
    for d in range(19,241):
        if d in forced:continue
        req=sorted(f for f in forced if d%f==0 and f<d)
        req=[f for f in req if not any(g!=f and g%f==0 for g in req)]
        if not req or d//2+len(req)>=128:continue
        K=(beta*d).__floor__();cap=20000
        r=subprocess.check_output(['./grid',str(d),str(K),str(cap),*map(str,req)],text=True).split()
        status=r[2]; nodes=int(r[3]);rows.append(dict(d=d,K=K,req=req,status=status,nodes=nodes,cap=cap))
        if status=='UNSAT':forced.add(d);print(t,d,status,nodes,flush=True,file=sys.stderr)
    out[t]=dict(rows=rows,new=[r['d'] for r in rows if r['status']=='UNSAT'],unknown=[r['d'] for r in rows if r['status']=='UNKNOWN'],product_divisor=str(lcm(*forced)),log_lower=log(lcm(*forced)))
    print(t,'done',out[t]['new'],flush=True,file=sys.stderr)
print(json.dumps(out,indent=2))
