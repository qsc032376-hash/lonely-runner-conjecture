from fractions import Fraction as F
from math import isqrt,prod,log
from functools import lru_cache
from pathlib import Path
import json
P=Path(__file__).resolve().parent
rows=json.loads((P/'audit12.json').read_text())
assert len(rows)==107 and len({r['p'] for r in rows})==107 and all(r['status']=='UNSAT' for r in rows)
primes=sorted(r['p'] for r in rows)
assert all(p!=19 and p>=2 and all(p%d for d in range(2,isqrt(p)+1)) for p in primes)

def alpha(m):
 if m<=6:return F(1,m+1)
 return {7:F(1,11),8:F(1,13),9:F(1,17),10:F(1,17)}[m]

@lru_cache(None)
def cheb(N,h):
 S=10**18; cells=128; C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
 assert 0<h<F(1,2) and 0<C<1
 ls=[]
 for i in range(1,cells+1):
  x=h*i/cells;y=(1-F(22,7)**2*x*x/2)/C
  if y>1:ls.append((S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__()))
 def powlo(l,e):
  v=S
  while e:
   if e&1:v=v*l//S
   e//=2
   if e:l=l*l//S
  return v
 def mass(d):return h*sum(powlo(l,2*d) for l in ls)/(2*cells*S)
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
 return dict(n=n,beta=str(beta),profile=ds,certificates=cs,prime_count=len(ps),primes=ps,product_lower=str(lo),product_upper_squared=str(hi2),log_lower=log(lo),log_upper=log(hi2)/2,integer_square_comparison=lo*lo>hi2)

def maximize(n,lower,hi):
 # Search one-millionth increments of the margin, retaining only exact successful comparisons.
 lo=0;assert certify(n,delta,lower)['integer_square_comparison']
 while hi-lo>1:
  mid=(hi+lo)//2
  if certify(n,delta+F(mid,10**6),lower)['integer_square_comparison']:lo=mid
  else:hi=mid
 return lo,certify(n,delta+F(lo,10**6),lower)

delta=F(1,19);a=[alpha(i) for i in range(1,11)]
m11,x=maximize(11,a,2000);m12,y=maximize(12,a+[delta+F(m11,10**6)],m11)
z=cheb(18,F(m12,10**6))
assert x['integer_square_comparison'] and y['integer_square_comparison'] and m12>0
r=dict(scope='Recomputed rank12 using 107 rerun gates; classical small-runner bounds only',margin11_micro=m11,margin12_micro=m12,eleven=x,twelve=y,rank12=z,rerun_nodes=sum(r['nodes'] for r in rows))
(P/'optimized.json').write_text(json.dumps(r,indent=2)+'\n')
for d in (x,y):print(d['n'],d['beta'],d['profile'],d['prime_count'],d['log_lower'],d['log_upper'])
print('margin micro',m11,m12,'rank12',z)
