#!/usr/bin/env python3
"""Pass 23: exact common-divisor descent and centered kernel certificates."""
from fractions import Fraction as Q
from math import comb, prod, isqrt
import json

def ceil(x): return -(-x.numerator//x.denominator)
q0=Q(2,19); b0=Q(10019,95000); T=Q(1,6000)

def W(s,b):
    return 1-s*b if s<=9 else 1-10*b+9*q0/17

def descent(b,T):
    rows=[]
    for m in range(1,10):
        s=11-m; w=W(s,b)
        assert w>0
        slack=1-m*b-T/w
        assert slack>0
        cap=(m/slack).__floor__()
        # For orders greater than cap: m ceil(b*l)/l < m*b+m/l < 1-T/W.
        orders=[l for l in range(2,cap+1) if Q(m*ceil(b*l),l)>=1-T/w]
        rows.append(dict(outside=m,W=str(w),finite_cutoff=cap,orders=orders,max_order=max(orders,default=1)))
    assert not rows[0]['orders']
    return dict(b=str(b),T=str(T),rows=rows,pair_gcd_bound=prod(r['max_order'] for r in rows),orders_tested=sum(max(0,r['finite_cutoff']-1) for r in rows))

# Check original kernel criterion for rank-ten one-dimensional core at D0.
n,k=20000,4; h=Q(1,n); D0=k*(n-1)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D0-j*n+2*k-1,2*k-1) for j in range(D0//n+1)),n**(2*k))
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
def tail(x,c): return 2*x*(c*n*x)**(-2*k)/(2*k-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<Q(1,15000)
assert (1-Q(18,15000))*(1-b0)**7*T>Q(1,15000)
a=descent(b0,T); critical=descent(q0,Q(0))
assert a['pair_gcd_bound']==496419840
assert critical['pair_gcd_bound']==470292480

# Directed integer Chebyshev mass lower bound as in pass17.
def cheb(h,D,N):
    C=1-Q(157,50)**2*h*h/2+Q(22,7)**4*h**4/24
    assert 0<C<1
    S=10**14; cells=32; ls=[]
    for i in range(1,cells+1):
        x=h*i/cells; y=(1-Q(22,7)**2*x*x/2)/C
        if y<=1:continue
        L=(S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__())
        assert L>=S;ls.append(L)
    def powlo(L,e):
        v=S
        while e:
            if e&1:v=v*L//S
            e//=2
            if e:L=L*L//S
        return v
    mass=h*sum(powlo(L,2*D) for L in ls)/(2*cells*S)
    assert mass>N
    return dict(D=D,N=N,h=str(h),cells=len(ls),mass_lower=str(mass),mass_approx=float(mass))
beta19=Q(10561,200000); beta20=Q(523,10000)
# Re-use ten-frequency forest lemma from pass17; verify strict positivity.
forest10=1-20*beta19+Q(8,125)+Q(1,171)
assert forest10>0 and beta20<Q(1,19)
k19=cheb(beta19-Q(1,19),12298,18)
k20=cheb(beta20-Q(1,20),745,19)
# For a signed unit four-circuit with c4=-c1-c2-c3,
# pair sums c1+c2, c1+c3, c1+c4 are pairwise nonproportional,
# and none is proportional to a circuit member. Verify in its rank-three basis.
C=[(1,0,0),(0,1,0),(0,0,1),(-1,-1,-1)]
S=[tuple(x+y for x,y in zip(C[0],c)) for c in C[1:]]
def prop(u,v): return all(u[i]*v[j]==u[j]*v[i] for i in range(3) for j in range(i+1,3))
assert all(not prop(s,c) for s in S for c in C)
assert all(not prop(S[i],S[j]) for i in range(3) for j in range(i+1,3))
print(json.dumps(dict(LRC19=dict(original_cutoff=79996,original_descent=a,critical_descent=critical,ten_frequency_good_lower=str(forest10),merge_certificate=k19),LRC20=dict(merge_certificate=k20,unit_four_circuit_pair_sum_checks=15),status='PASS'),indent=2))
