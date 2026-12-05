from fractions import Fraction as Q
from math import comb, factorial, isqrt, prod
import json
# LRC20: choose an enlarged arc below the Chen-Cusick threshold.
b=Q(523,5000); beta=b/2; h=beta-Q(1,20)
assert beta<Q(1,19) and 9*b<1 and 5*b<1 and b<Q(1,6)
# Exact volume of a slab in the unit four-cube.
def cdf(x):
    return sum((-1)**j*comb(4,j)*max(Q(0),x-j)**4 for j in range(5))/factorial(4)
T=cdf(Q(5,2))-cdf(Q(3,2))
assert T==Q(115,192) and T>Q(1,2) and T>b
# Equally spaced conditional solutions, m>=2.
assert Q(2)*b<1
assert all(b+Q(1,m)<=Q(1,2) for m in range(3,20))
assert b+Q(1,20)<Q(1,2)
def B(N,t):return sum((-1)**j*comb(N,j)*b**j for j in range(t+1))
rows={}
for d in (3,4):rows[f'd{d}_girth_ge4']=B(d+11,3)
for d in range(5,9):
    N=d+11
    rows[f'd{d}_girth_ge5']=B(N,5)-(2*comb(N,4)//5)*(T*b**4-b**5)
assert min(rows.values())>0
# Exact certificate for positive Fourier Chebyshev kernel, as in pass17.
S=10**14; cells=32
C=1-Q(157,50)**2*h*h/2+Q(22,7)**4*h**4/24
assert 0<C<1
ls=[]
for i in range(1,cells+1):
    x=h*i/cells; y=(1-Q(22,7)**2*x*x/2)/C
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
assert hi>=643 and mass(hi)>19 and mass(hi-1)<=19
# LRC19: exact grid-slot sanity checks for distinct nondivisible frequencies.
# On t=(l+1/19)/w, l=j+m*(w/19), w divisible by 19,
# every nondivisible speed has exactly two strictly bad phases among m=0..18.
checks=0; two_small_checks=0
for w in range(19,191,19):
    for j in range(w//19):
        t=Q(19*j+1,19*w)
        for u in range(1,201):
            if u%19==0:continue
            slots=[]
            for m in range(19):
                x=u*(t+Q(m,19)); x-=x.__floor__()
                dist=min(x,1-x)
                assert dist!=Q(1,19)
                if dist<Q(1,19):slots.append(m)
            assert len(slots)==2
            checks+=1
            if j==0 and u<w:
                assert set(slots)=={0,(-pow(u,-1,19))%19}
                two_small_checks+=1
# Recheck cutoff from pass20, avoiding a new or enlarged cutoff.
profile=[9,12,32,54,87,104,147,288,852,12298]
M=10**5*prod(profile); n=38*M; k=128; D19=k*(n-1)
assert 72*n<2**k and D19>=79996
out={'LRC19':{'cutoff':str(D19),'grid_slot_regression_checks':checks,'small_frequency_slot_checks':two_small_checks,'necessary_max_number_below_unique_19_multiple':2,'scope':'Conditional residual rank-one core at rank ten at D19; previous pass20 premises'},'LRC20':{'D':hi,'b':str(b),'h':str(h),'mass_lower':str(mass(hi)),'mass_lower_approx':float(mass(hi)),'previous_mass_lower_approx':float(mass(hi-1)),'five_circuit_factor':str(T),'bounds':{k:str(v) for k,v in rows.items()},'min_bound_approx':float(min(rows.values())),'rank_lower_bound':11,'rank11_core':'one connected nullity-eleven core, proper flat nullity <=2; d=1,2 or d=3,4 with girth<=3 or d=5..8 with girth<=4'},'status':'PASS'}
print(json.dumps(out,indent=2))
