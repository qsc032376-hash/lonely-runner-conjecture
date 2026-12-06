from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,sys
P=Path(__file__).parent.resolve()
ps=list(map(int,(P/'decisive-primes.txt').read_text().split()))
path=P/'audit12.json'
rows=json.loads(path.read_text()) if path.exists() else []
done={r['p'] for r in rows}
ps=[p for p in ps if p not in done][:int(sys.argv[1])]
def run(p):
 a=subprocess.check_output([str(P/'audit12'),str(p),str(p//19),'12','2000000'],text=True).split()
 assert int(a[0])==p
 if a[1]=='SAT':
  w=list(map(int,a[3:]));assert len(w)<=12 and all(any(min(u*t%p,-u*t%p)<=p//19 for u in w) for t in range(1,p))
 return dict(p=p,status=a[1],nodes=int(a[2]),witness=list(map(int,a[3:])))
with ThreadPoolExecutor(max_workers=4) as e:
 for r in e.map(run,ps):
  rows.append(r);print(r,flush=True)
  path.write_text(json.dumps(rows,indent=2)+'\n')
print('TOTAL',len(rows),'UNSAT',sum(r['status']=='UNSAT' for r in rows), 'NODES',sum(r['nodes'] for r in rows))
