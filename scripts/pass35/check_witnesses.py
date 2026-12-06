from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json
P=Path(__file__).resolve().parent
r=json.loads((P/'results.json').read_text());j=json.loads((P/'joint-results.json').read_text())
b=F(2,19);A={int(m):F(a) for m,a in r['aligned_good_lower'].items()}
checks=0
for row in j['rows']:
    m=row['m']
    for d,orders in row['witnesses'].items():
        d=int(d);assert len(orders)==m and lcm(*orders)==d and all(d%l==0 and l>1 for l in orders)
        for e in range(2,d+1):
            if d%e:continue
            z=[l//gcd(l,d//e) for l in orders];z=[l for l in z if l>1];k=len(z);assert k>0
            total=F(0)
            for l in z:
                n=2*l//19;q=F(2*l%19,19)
                total+=F(n,l)+min(F(1),q/A[k])/l if A[k] else F(n+int(q>0),l)
            assert total>=1,(d,e,orders,total)
            checks+=1
assert j['maximum']==3360 and len(j['allowed_divisors'])==171
assert all(row['unknown']==0 for row in j['rows'])
print('PASS',checks,'divisor-profile witness checks')
