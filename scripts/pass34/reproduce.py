import json, subprocess, math
from pathlib import Path
P=Path(__file__).resolve().parent
CAP=3000000
jobs=[('prime',p,[]) for p in (157,173,191,193,197,199,211)]+[('grid',d,r) for d,r in [(185,[5,37]),(194,[2]),(202,[2]),(213,[3,71]),(214,[2]),(215,[5,43]),(218,[2]),(219,[3,73]),(226,[2,113]),(235,[5,47])]]
for name in ('fast','square_fast'):
    subprocess.run(['g++','-O3','-std=c++17',str(P/(name+'.cpp')),'-o',str(P/name)],check=True)
rows=[]
for kind,d,req in jobs:
    K=d//19
    s=subprocess.check_output([str(P/'fast'),str(d),str(K),str(CAP),*map(str,req)],text=True).split()
    row=dict(kind=kind,d=d,K=K,req=req,status=s[1],nodes=int(s[2]))
    if s[1]=='SAT':
        v=list(map(int,s[3:]));assert len(v)<=12 and all(0<u<=d//2 for u in v)
        assert all(any(min(a*u%d,-a*u%d)<=K for u in v) for a in range(1,d//2+1))
        assert all(any(u%f==0 for u in v) for f in req)
        assert d%2 or sum(u%2==0 for u in v)<=10
        row['witness']=v
    rows.append(row)
squares=[]
for p,end in [(17,0),(19,2)]:
    for line in subprocess.check_output([str(P/'square_fast'),str(p),str(CAP),'0',str(end)],text=True).splitlines():
        p0,b,status,nodes,*rest=line.split();assert int(p0)==p
        squares.append(dict(p=p,d=p*p,branch=int(b),status=status,nodes=int(nodes)))
assert len(rows)==17 and len(squares)==4
assert all(r['status']=='UNSAT' for r in squares)
assert all(r['status']==('SAT' if r['d']==194 else 'UNSAT') for r in rows)
old=19757416480684690507873051323335401269882837885730038480
D=math.lcm(old,*(r['d'] for r in rows if r['status']=='UNSAT'),289,361)
new=[101,107,109,157,173,191,193,197,199,211]
assert all(D%p==0 and old%p!=0 for p in new)
assert D==old*17*19*math.prod(new)
result=dict(scope='LRC19 twelve-frequency obstruction; no rank increase',original_backlog=18,additional_checks=1,original_unknown=0,unsat_checks=18,sat_relaxations=1,cap=CAP,rows=rows,square_branches=squares,total_nodes=sum(r['nodes'] for r in rows+squares),new_primes=new,mandatory_prime_count=42,product_divisor=str(D),log_lower=math.log(D),log_upper=1043.4091819845203)
(P/'verified.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
