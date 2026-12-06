from fractions import Fraction as F
from math import prod,isqrt
from pathlib import Path
import json
x=json.loads(Path(__file__).with_name('results.json').read_text())
y=json.loads(Path(__file__).with_name('lift23-results.json').read_text())
extension=json.loads(Path(__file__).with_name('extend-results.json').read_text())
for tag in ('19','20'):
    update={z['p']:z for z in extension}
    x['prime_gates'][tag]=[update.get(z['p'],z) for z in x['prime_gates'][tag]]
for row in y:
    assert row['rows'][-1]['even_counts']==[11]
    assert row['rows'][-1]['canonical']==1
rows={}
for tag,beta in [('19',F(1,19)),('20',F(13,250))]:
    b=2*beta;mandatory=sorted({z['p'] for z in x['prime_gates'][tag] if z['status']=='UNSAT'}|{23})
    info=[]
    for p in mandatory:
        k=(p*b).__floor__();q=p*b-k
        allowed=[];excluded_card=[];excluded_mean=[]
        for s in range(1,12):
            m=12-s;hi=(p*b).__ceil__()
            if m*hi<p:excluded_card.append(s);continue
            need=p-m*k
            if need>0 and (1-s*b)*need>m*q:excluded_mean.append(s);continue
            allowed.append(s)
        assert allowed
        info.append(dict(p=p,allowed_multiplicities=allowed,excluded_cardinality=excluded_card,excluded_expectation=excluded_mean))
    rows[tag]=dict(mandatory_primes=mandatory,mandatory_product=prod(mandatory),multiplicities=info)
namespace={}
exec(Path(__file__).with_name('verify.py').read_text().split('profiles=[]')[0],namespace)
cheb=namespace['cheb'];alpha=namespace['alpha']
D19=[cheb(12,alpha(m)-F(1,19)) for m in range(1,11)]
n=x['best']['n'];k=1
while 48*n>=2**k:k+=1
D=k*(n-1);assert 48*n<2**k
profile=[d for d,z in D19]+[D]
P=prod(profile);B=isqrt(11**11*P*P)
for tag,ds,maxv in [('19',profile,B),('20',x['LRC20_12_speed']['degrees'],x['LRC20_12_speed']['primitive_max'])]:
    rows[tag]['primitive_speed_max']=maxv
    rows[tag]['rank_profile']=ds
    rows[tag]['product_upper']=12**60*prod(ds)**12
    assert rows[tag]['product_upper']>rows[tag]['mandatory_product']
print(json.dumps(dict(new_23_gate=True,rows=rows,rank11_12_frequency_LRC19_dirichlet=dict(n=n,k=k,D=D),status='PASS'),indent=2))
