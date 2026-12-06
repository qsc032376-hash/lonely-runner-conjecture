"""Exact arithmetic for the standalone rank-12 argument.
Re-run prime_cover.cpp to regenerate the set-cover results; this file checks arithmetic.
"""
from fractions import Fraction as F
from math import isqrt, prod, log
from pathlib import Path
import json
P=Path(__file__).resolve().parent
rows=[]
for line in (P/'gate-results.tsv').read_text().splitlines():
    p,status,nodes,*w=line.split();p=int(p);nodes=int(nodes)
    assert p>=2 and p!=19 and all(p%d for d in range(2,isqrt(p)+1))
    assert status in ('UNSAT','SAT')
    row=dict(p=p,status=status,nodes=nodes,K=p//19)
    if status=='SAT':
        v=list(map(int,w));assert len(v)<=12 and all(0<u<=p//2 for u in v)
        assert all(any(min(a*u%p,-a*u%p)<=p//19 for u in v) for a in range(1,p))
        row['witness']=v
    rows.append(row)
assert len(rows)==len({x['p'] for x in rows})==188
primes=sorted(x['p'] for x in rows if x['status']=='UNSAT')
assert len(primes)==175

def alpha(m):
    if m<=6:return F(1,m+1)
    return {7:F(1,11),8:F(1,13),9:F(1,17),10:F(1,17)}[m]

def cheb(N,h):
    S=10**14; C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
    assert 0<C<1
    ls=[]
    for i in range(1,33):
        x=h*i/32;y=(1-F(22,7)**2*x*x/2)/C
        if y>1:ls.append((S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__()))
    def powlo(l,e):
        v=S
        while e:
            if e&1:v=v*l//S
            e//=2
            if e:l=l*l//S
        return v
    def mass(d):return h*sum(powlo(l,2*d) for l in ls)/(64*S)
    lo,hi=0,1
    while mass(hi)<=N:hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if mass(mid)>N:hi=mid
        else:lo=mid
    assert mass(hi)>N
    return dict(D=hi,h=str(h),mass_lower=str(mass(hi)))

def certify(n,beta,lower):
    cs=[cheb(n,a-beta) for a in lower];ds=[x['D'] for x in cs]
    assert len(ds)==n-1 and ds==sorted(ds)
    ps=[p for p in primes if (p*beta).__floor__()<=p//19]
    lo=prod(ps);hi2=n**(n*(n-2))*prod(ds)**(2*n)
    assert lo*lo>hi2
    return dict(n=n,beta=str(beta),profile=ds,certificates=cs,prime_count=len(ps),primes=ps,product_lower=str(lo),product_upper_squared=str(hi2),log_lower=log(lo),log_upper=log(hi2)/2,integer_square_comparison=True)

delta=F(1,19);a=[alpha(i) for i in range(1,11)]
b11=delta+F(3,3125);b12=delta+F(9,12500)
x=certify(11,b11,a);y=certify(12,b12,a+[b11]);z=cheb(18,b12-delta)
assert x['prime_count']==83 and y['prime_count']==107 and z['D']==2635
result=dict(scope='Standalone computer-assisted rank12 argument; not full LRC19',tested=len(rows),unsat=len(primes),sat=len(rows)-len(primes),nodes=sum(x['nodes'] for x in rows),eleven=x,twelve=y,rank12=z)
(P/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
for r in (x,y):print(r['n'],r['beta'],r['prime_count'],r['profile'],r['log_lower'],r['log_upper'])
print('Rank12:',z,'nodes',result['nodes'],'PASS')
