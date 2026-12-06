from fractions import Fraction as F
from math import isqrt, prod
import json

# Conservative upper bound for cos(pi*h), using 157/50 < pi < 22/7.
# Taylor remainder is negative after the fourth degree term for 0 < pi*h < pi/2.
# Laurent array stores coefficients of 2*P**d*T_d(Q*(z+z**(-1))/(2*P)).
def degree(N,h):
    C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
    assert 0<C<1 and 0<h<F(1,2)
    P,Q=C.numerator,C.denominator
    prev=[2]; cur=[Q,Q]; scale=4*P*P
    d=1
    while True:
        assert len(cur)==d+1 and all(a>=0 for a in cur) and cur==cur[::-1]
        ss=sum(a*a for a in cur)
        if ss>N*scale:
            return dict(degree=d,h=str(h),C=str(C),mean_lower_decimal=str(float(F(ss,scale))),exact_excess_numerator_bits=(ss-N*scale).bit_length())
        nxt=[0]*(d+2)
        for j,a in enumerate(cur):
            nxt[j]+=Q*a;nxt[j+1]+=Q*a
        for j,a in enumerate(prev):nxt[j+1]-=P*P*a
        prev,cur=cur,nxt;scale*=P*P;d+=1
        assert d<=1000

# Verify only arithmetic, not external computer-assisted LRC claims.
rows=[]
for k in range(1,15):
    h=F(1,k+1)-F(1,19)
    r=degree(18,h); r['rank']=k; r['total_runners_assumption']=k+1
    rows.append(r)
    print(k,r,flush=True)
assert rows[11]['h']=='6/247'
assert rows[13]['h']=='4/285'
# Arithmetic audit of the Table 1 prime products in arXiv:2604.23906v3.
def primes(lo,hi):return [p for p in range(lo,hi+1) if p>1 and all(p%d for d in range(2,isqrt(p)+1))]
gates=[]
for k,ps in [(10,primes(127,467)),(11,[23]+primes(131,577)),(12,[p for p in primes(167,733) if p!=173])]:
    # B_k = (binom(k+1,2)**(k-1)/k)**k
    B=F((k*(k+1)//2)**(k-1),k)**k
    M=prod(ps)
    assert M>=B
    gates.append(dict(k=k,primes=len(ps),prime_product=str(M),bound=str(B),product_exceeds_bound=True))
    print('table audit',k,len(ps),'PASS',flush=True)
with open('results.json','w') as f:json.dump(dict(scope='conditional transfer only; external prime gates not independently verified',rows=rows,table1_arithmetic=gates),f,indent=2)
