#!/usr/bin/env python3
"""Exact constants for the nullity-ten structural theorem; see pass10 proof."""
from fractions import Fraction as Q
from math import comb
import json
n,k=20000,4
D=k*(n-1); h=Q(1,n); delta=Q(1,19); b=2*(delta+2*h); q0=2*delta
assert 0<b<Q(1,6) and 9*b<1
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1) for j in range(D//n+1)),n**(2*k))
def tail(x,c): return 2*x*(c*n*x)**(-2*k)/(2*k-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<1
weight=(1-eps)**18
required=eps/weight

def bonf(N,t): return sum((-1)**j*comb(N,j)*b**j for j in range(t+1))
def five(N): return bonf(N,5)-(comb(N,4)//5)*(b**4-b**5)

# Uniform core, nullity nine, d>=3; all remaining coordinates are coloops.
uniform9={d:bonf(d+9,3 if d<5 else 5) for d in range(3,10)}
parallel9=1-10*b+9*q0/17
simple9=1-11*b+Q(29,2)*b*b
core9=min(parallel9,simple9,*uniform9.values())
C9=min((1-9*b)**2,core9*(1-b)**8)
assert C9>required
# If a rank-nine component and another rank-one component exist, at most
# eight other coordinates remain; nullity-one peeling has groups <=2.
split10=C9*(1-2*b)**4
peel2=C9*(1-2*b)
assert min(split10,peel2,(1-9*b)**2)>required
rows=[]
def record(kind,d,g,core):
    # d+10 core characters, remaining 8-d independent coloops.
    good=core*(1-b)**(8-d)
    assert good>required,(kind,d,g,float(good),float(required))
    rows.append(dict(kind=kind,d=d,girth=g,core_good_lower=str(core),core_good_lower_approx=float(core),torus_good_lower=str(good),torus_good_lower_approx=float(good),kernel_gap_approx=float(weight*good-eps)))
for d in range(3,9):
    record('uniform',d,None,bonf(d+10,3 if d<5 else 5))
for d in range(5,9):
    record('girth>=5',d,None,five(d+10))
# Delete one element of a shortest circuit; all other circuits have length >=d+2-g.
for d,g,t in [(4,2,3),(5,2,5),(5,3,3),(6,2,5),(6,3,5),(7,2,5),(7,3,5),(7,4,5),(8,2,5),(8,3,5),(8,4,5)]:
    assert d+2-g>=(4 if t==3 else 5)
    # A 5-wise bound with possible size-five circuits; applies also if none.
    core=(bonf(d+9,3) if t==3 else bonf(d+9,5) if d+2-g>=6 else five(d+9))-b
    record('delete shortest circuit member',d,g,core)
# Girth four: triples independent, a four-circuit and its five-element
# supersets have a combined correction (1-(N-4)*b)*(P4-b^4).
record('girth four, third-order Bonferroni',4,4,bonf(14,3))
for d in (5,6):
    N=d+10
    factor=1-(N-4)*b
    assert factor<0
    cap4=comb(N,3)//4
    cap5=comb(N,4)//5
    core=bonf(N,5)+cap4*factor*(b**3-b**4)-cap5*(b**4-b**5)
    record('girth four, grouped fifth-order correction',d,4,core)
# Remaining possibilities; uniform d>=3 excluded and girth<=d.
remaining={}
for d in range(1,9):
    if d<=2:
        remaining[d]='not fully classified'
    else:
        remaining[d]=[g for g in range(2,d+1) if not (d>=5 and g>=5) and not any(x['d']==d and x['girth']==g for x in rows)]
assert remaining[7]==remaining[8]==[] and remaining[6]==[] and remaining[5]==[] and remaining[4]==[3]
print(json.dumps(dict(D=D,b=str(b),epsilon_approx=float(eps),required_good_measure_approx=float(required),C9=str(C9),C9_approx=float(C9),split10_good_lower_approx=float(split10),peel2_good_lower_approx=float(peel2),all_small_components_good_lower_approx=float((1-9*b)**2),cases=rows,remaining=remaining,status='PASS',scope='Necessary rank-ten matroid structure, not rank>=11 or full LRC19'),indent=2))
