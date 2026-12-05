from fractions import Fraction as Q
from math import comb,prod,isqrt,gcd
import json
# LRC20: centered transfer with the established 11-speed 1/19 bound.
h=Q(1,19)-Q(1,20)
c=Q(157,50)-Q(22,7)**3*h*h/6
assert c>0
n,k=315,5
D=k*(n-1)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1) for j in range(D//n+1)),n**(2*k))
E=(n*c*h)**(-2*k)
assert D==1570 and Z>19*E
# Additional positive Chebyshev kernel using pass17's mass lower bound.
S=10**14; cells=32
C=1-Q(157,50)**2*h*h/2+Q(22,7)**4*h**4/24
assert 0<C<1
ls=[]
for i in range(1,cells+1):
    x=h*i/cells
    y=(1-Q(22,7)**2*x*x/2)/C
    if y<=1:continue
    l=(S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__())
    assert l>=S
    ls.append(l)
def powlo(l,e):
    v=S
    while e:
        if e&1:v=v*l//S
        e//=2
        if e:l=l*l//S
    return v
def mass(d):return h*sum(powlo(l,2*d) for l in ls)/(2*cells*S)
lo,hi=0,1
while mass(hi)<=19:hi*=2
while hi-lo>1:
    mid=(hi+lo)//2
    if mass(mid)>19:hi=mid
    else:lo=mid
assert mass(hi)>19 and mass(hi-1)<=19
# LRC19: same maximal-minor bound and cutoff as pass19.
profile=[9,12,32,54,87,104,147,288,852,12298]
B=10**5*prod(profile); n19=38*B; k19=128; D19=k19*(n19-1)
assert D19>=79996 and 72*n19<2**k19
# Small exhaustive regression of the equality-pair arithmetic, not the theorem.
# t=a/(19*g) and u_j*t=+1/19, u_k*t=-1/19 imply the reduced sum divisible by 19.
pair_checks=0
for u in range(1,81):
    for v in range(u+1,81):
        if u%19==0 or v%19==0:continue
        g=gcd(u,v)
        for a in range(1,19):
            if a*(u//g)%19==1 and a*(v//g)%19==18:
                assert (u//g+v//g)%19==0
                for pivot in range(19,153,19):
                    if pivot%g==0:assert (Q(a,19*g)*pivot).denominator==1
                pair_checks+=1
out={'LRC20':{'h':str(h),'first_degree':D,'n':n,'k':k,'Z_over_19E':float(Z/(19*E)),'chebyshev_degree':hi,'chebyshev_mass_lower':str(mass(hi)),'chebyshev_mass_lower_approx':float(mass(hi)),'previous_mass_lower_approx':float(mass(hi-1)),'cells_used':len(ls),'rank_lower_bound':11,'external_dependency':'Chen-Cusick classical bound for 11 nonzero speeds'},'LRC19':{'profile':profile,'B':str(B),'cutoff':str(D19),'margin':str(Q(1,n19)),'kernel_ratio_upper':float(Q(72*n19,2**k19)),'pair_regression_checks':pair_checks,'necessary_condition':'At rank ten and rank-one core, exactly one 19-divisible frequency p0; some nondivisible pair u,v has (u+v)/gcd(u,v) divisible by 19 and gcd(u,v) does not divide p0.'},'status':'PASS'}
print(json.dumps(out,indent=2))
