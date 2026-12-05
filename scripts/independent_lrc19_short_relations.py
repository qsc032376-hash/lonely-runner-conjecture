#!/usr/bin/env python3
"""Exact finite arithmetic for short-relation structural reduction, 19 runners."""
from fractions import Fraction as F
from math import comb, gcd
from functools import reduce
import json

K=18

def threshold(m):
    # sin(pi/19) < pi/19 < 22/133
    return F(22,133)**(2*m) / F(comb(2*m,m),4**m)**K

def audit_rank_one(m=12):
    C=comb(2*m,m)
    w=[F(comb(2*m,m-j),C) for j in range(m+1)]
    cutoff=F(49,100)
    target=F(1,10000)
    assert threshold(m)<target<1-2*cutoff
    checked=[]
    pruned=0
    def walk(a,product,lo):
        nonlocal pruned
        if len(a)>=2 and sum(a)%2==1 and reduce(gcd,a)==1:
            total=F(1)
            for j in range(1,m//max(a)+1):
                term=F(1)
                for v in a:term*=w[j*v]
                total+=2*(-1)**j*term
            assert total>=target,(a,total)
            checked.append((a,total))
        if len(a)==K:return
        for j in range(lo,m+1):
            p=product*w[j]
            if p<=cutoff:
                pruned+=1
                break
            walk(a+(j,),p,j)
    walk((),F(1),1)
    a,val=min(checked,key=lambda row:row[1])
    return {'m':m,'exact_cases':len(checked),'pruned_prefixes':pruned,'minimum_pattern':a,'minimum_ratio':str(val),'minimum_ratio_approx':float(val),'uniform_lower_bound':str(target),'bad_upper_ratio':str(threshold(m)),'bad_upper_ratio_approx':float(threshold(m)), 'patterns':[{'abs_coeffs':a,'ratio':str(v)} for a,v in checked]}

if __name__=='__main__':
    assert threshold(9)<1
    print(json.dumps({'odd_relation':{'m':9,'bad_upper_ratio':str(threshold(9)),'bad_upper_ratio_approx':float(threshold(9))},'rank_one':audit_rank_one(),'scope':'Any counterexample has an odd-sum integer relation with infinity norm <=9, and at least two linearly independent integer relations with infinity norm <=12. No unrestricted proof.'},indent=2))
