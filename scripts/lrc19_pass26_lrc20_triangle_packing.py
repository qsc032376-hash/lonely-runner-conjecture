#!/usr/bin/env python3
from fractions import Fraction as Q
from math import comb, isqrt
from functools import lru_cache
import json

# LRC20: triangle count and corrected third-order Bonferroni.
N=15; b=Q(13,125)
assert b+Q(1,3)<Q(1,2)
packing=[]
for t in range(comb(N,2)//3+1):
    a,r=divmod(3*t,N)
    low=4*((N-r)*comb(a,2)+r*comb(a+1,2))
    high=(N-2)*(comb(N,2)-3*t)
    if low<=high:packing.append(t)
assert max(packing)==22
for k in range(N+1):
    assert sum((-1)**j*comb(k,j) for j in range(4))+Q(4,N)*comb(k,4)<=int(k==0)
B3=sum((-1)**j*comb(N,j)*b**j for j in range(4))
c=1-Q(4,N)*(N-3)*b
assert c>0 and c*b*b/2>b**3
lower=B3-22*(c*b*b/2-b**3)-5*c*b*b/4
# At most two four-circuit extensions per independent triple.
F=2*comb(N,3)//4
independent4=comb(N,4)-(N-3)*22-F
assert independent4>0
stronger=lower+Q(4,N)*independent4*b**4
assert lower==Q(8303,39062500) and stronger==Q(402510649,14648437500) and lower>0

# LRC19: simultaneous grid exact-cover relaxation, with pivot phase a/p.
# A type (z,r) gives a nonaligned phase z*a/R and signed shift r*j/19.
# z ranges over all nonzero residues mod R, r over all nonzero residues mod 19.
# The period reduction proof ensures R=p^J, p^(J-1)<=9 < p^J.
def catalogue(p,J):
    R=p**J
    A=[a for a in range(1,R//2+1) if a%p and 19*min(a%p,p-a%p)>p]
    assert A
    M=19*R
    masks=set(); valid_types=0
    for z in range(1,R):
        for r in range(1,19):
            mask=0
            for i,a in enumerate(A):
                bad=[j for j in range(19) if min((19*z*a+r*j*R)%M,(-19*z*a-r*j*R)%M)<R]
                assert len(bad)==2
                if any(j in (0,1,18) for j in bad):break
                mask|=sum(1<<(16*i+j-2) for j in bad)
            else:
                masks.add(mask);valid_types+=1
    adj=[[] for _ in range(16*len(A))]
    for m in sorted(masks):
        for j in range(len(adj)):
            if m>>j&1:adj[j].append(m)
    @lru_cache(None)
    def rec(mask):
        if not mask:return 1
        i=(mask&-mask).bit_length()-1
        return sum(rec(mask^m) for m in adj[i] if m&mask==m)
    count=rec((1<<len(adj))-1)
    return dict(p=p,J=J,R=R,representative_grids=len(A),types_tested=18*(R-1),valid_types=valid_types,distinct_masks=len(masks),exact_covers=count,states=rec.cache_info().currsize)

# If p divides at least two normalized frequencies, m<=9 outside speeds.
# Critical goodness is zero measure. At a positive-measure good set of the
# aligned group, shifts j/p imply m*ceil(2p/19)/p >= 1.
# Since ceil(x)<x+1, this implies p < m/(1-2m/19) <= 171.
assert max(Q(m)/(1-Q(2*m,19)) for m in range(1,10))==171
primes=[p for p in range(2,171) if all(p%d for d in range(2,isqrt(p)+1)) and p!=19]
possible=[p for p in primes if 9*((2*p+18)//19)>=p]
rows=[]
for p in possible:
    J=1
    while p**J<=9:J+=1
    assert p**(J-1)<=9<p**J
    rows.append(catalogue(p,J))
assert [r['p'] for r in rows if r['exact_covers']]==[2,3]
prime_rows=[catalogue(p,1) for p in possible]
assert [r['p'] for r in prime_rows if r['exact_covers']]==[2,3]
print(json.dumps(dict(LRC20=dict(cutoff=868,triangle_cap=max(packing),unit_triangle_cap=5,packing_tests=comb(N,2)//3+1,pointwise_checks=N+1,independent_four_sets_min=independent4,good_lower=str(lower),good_lower_approx=float(lower),stronger_good_lower=str(stronger),stronger_good_lower_approx=float(stronger),remaining_dimensions=[1,2,3]),LRC19=dict(prime_search_limit_exclusive=171,primes_tested_by_divisibility=len(primes),possible_primes=possible,first_offending_prime_power_rows=rows,prime_denominator_rows=prime_rows,total_type_checks=sum(r['types_tested'] for r in rows+prime_rows),surviving_prime_factors=[2,3]),status='PASS'),indent=2))
