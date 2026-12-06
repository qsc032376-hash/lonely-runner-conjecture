from fractions import Fraction as F
from math import isqrt,prod
import json

def certificate(h,N):
    S=10**14;C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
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
    return dict(D=hi,h=str(h),mass_lower=str(mass(hi)))
# The classical LRC for at most six moving speeds, elementary union bound,
# and classical Chen-Cusick result
# for ten moving speeds, 1/(2*10-3)=1/17, are used here.
beta=F(1,19)+F(1,1000000)
rows=[]
for r in range(1,11):
    alpha=max(F(1,r+1) if r<=6 else F(1,2*r),F(1,17))
    rows.append(dict(r=r,alpha=str(alpha),**certificate(alpha-beta,11)))
profile=[x['D'] for x in rows]
assert profile==sorted(profile)
B=10**5*prod(profile)
assert F(1,38*B)<beta-F(1,19)
# For any 11 speeds, L>1/19 from strict critical classification.
# If L<=beta, rational denominator <=2B by max-min piecewise linearity.
# Universal margin h >=1/(38B). Use Dirichlet-power transfer to avoid
# precision loss in the Chebyshev calculation at very small h.
n=38*B;k=1
while 72*n>=2**k:k+=1
D=k*(n-1)
assert 72*n<2**k
print(json.dumps(dict(threshold=str(beta),rank_profile=rows,normalized_speed_bound=str(B),universal_margin=str(F(1,n)),LRC19_rank11_degree=str(D),n=str(n),k=k,ratio_upper=str(F(72*n,2**k))),indent=2))
