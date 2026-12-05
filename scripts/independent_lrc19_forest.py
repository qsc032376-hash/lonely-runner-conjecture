#!/usr/bin/env python3
"""Exact constants for the weighted forest bound on rank-nine configurations."""
from fractions import Fraction as Q
from math import comb
import json
n,k=10000,4
D=k*(n-1); p=2*k; h=Q(1,10000); a=Q(1,19)+h
assert 0<h<Q(1,30)<a<Q(1,2)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1)),n**p)
A=1-2*a; q=1-A

def tail(x,c): return 2*x*(c*n*x)**(-p)/(p-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
L=q/A; H=q*(1+L**2)
assert 0<eps<1 and 0<H<L<Q(1,8)
def gap(e,higher=0):
    return 1-9*eps/A-(9*L-e*L**2-higher*(L-H))/(1-eps)
assert gap(5)>0 and gap(4)<0
assert gap(2,4)>0
# A triangle component of size k has k-1 forest edges and 9-k outside
# vertices whose supports meet all three disjoint basis supports.
triangle=[]
for size in range(3,6):
    g=gap(size-1,9-size)
    assert g>0
    triangle.append(dict(component_size=size,forest_edges=size-1,high_support_outside=9-size,gap=str(g),gap_approx=float(g)))
rows=[]
for e in range(5):
    possible=[z for z in range(10) if gap(e,z)>0]
    rows.append(dict(forest_edges=e,minimum_improved_vertices=min(possible) if possible else None))
print(json.dumps(dict(degree=D,mean=str(A),epsilon=str(eps),L=str(L),H=str(H),L_approx=float(L),H_approx=float(H),forest_gaps=[dict(edges=e,gap=str(gap(e)),approx=float(gap(e))) for e in range(9)],triangle_checks=triangle,improvement_thresholds=rows,status='PASS',scope='Necessary structural constraints conditional on rank exactly 9; not unrestricted rank 10 or LRC19'),indent=2))
