#!/usr/bin/env python3
from fractions import Fraction as Q
from math import comb
import json
n,k,L=285,3,16
D=k*(n-1); p=2*k
a=Q(553,10000); h=a-Q(1,19)
assert 0<h<Q(1,30)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1)), n**p)
x=h*n; stop=Q(n,30); total=Q(0); cells=0
while x<stop:
    y=min(Q((x*L).__floor__()+1,L),stop)
    assert x<y
    def dist(t): return abs(t-round(t))
    u=min(Q(1),Q(22,7)*max(dist(x),dist(y)))
    total+=u**p*(x**(1-p)-y**(1-p))
    x=y;cells+=1
first=2*total/(n*(p-1)*Q(313,100)**p)
last=2*Q(1,30)*(Q(2*n,30))**(-p)/(p-1)
eps=(first+last)/Z
A=1-2*a
assert 0<eps<1
rows=[]
for r in range(9):
    gap=A-(18-r)*eps-r*(1-A)/(1-eps)
    assert gap>0
    rows.append(float(gap))
print(json.dumps(dict(n=n,k=k,D=D,subdivision=L,cells=cells,a=str(a),A=str(A),Z=str(Z),epsilon_upper_approx=float(eps),min_gap_approx=min(rows),rank_gaps_approx=rows,exact_checks='9/9 PASS',scope='Rank >= 9 at D=852; not unrestricted LRC19'),indent=2))
