#!/usr/bin/env python3
"""Exact rational constants for the rank-nine convolution-kernel reduction."""
from fractions import Fraction as Q
from math import comb
import json
n,k,den=474,4,390
D=k*(n-1)
eta=Q(1,den)
t=k*(n-1)
c=sum((-1)**j*comb(2*k,j)*comb(t-j*n+2*k-1,2*k-1) for j in range(t//n+1))
# Cross-check the coefficient by direct integer convolution.
p=[1]
for _ in range(2*k):
    a=[0]*(len(p)+n-1)
    s=0
    for i in range(len(a)):
        if i<len(p): s+=p[i]
        if i>=n: s-=p[i-n]
        a[i]=s
    p=a
assert p[t]==c and sum(p)==n**(2*k)
Z=Q(c,n**(2*k))
A=1-2*(Q(1,19)+eta)
eps=2*eta*Q(den,2*n)**(2*k)/((2*k-1)*Z)
assert 0<eps<1 and 0<A<1
rows=[]
for r in range(9):
    gap=A-(18-r)*eps-r*(1-A)/(1-eps)
    assert gap>0
    rows.append(dict(r=r,gap=str(gap),approx=float(gap)))
print(json.dumps(dict(n=n,k=k,degree=D,eta=str(eta),normalizing_coefficient=c,normalization=str(Z),A=str(A),epsilon_bound=str(eps),epsilon_approx=float(eps),rank_checks=rows,coefficient_bound_reduction=float(Q(600000,D)),status='PASS'),indent=2))
