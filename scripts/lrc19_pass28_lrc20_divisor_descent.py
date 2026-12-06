#!/usr/bin/env python3
from math import gcd,lcm,prod,comb,isqrt
from collections import defaultdict,Counter
from itertools import product
from fractions import Fraction as F
import json

# LRC19: exact-cover lifts, signed types and cross-prime count constraints.
def test(q,r):
    A=[a for a in range(q) if 19*min(a%r,(-a)%r)>r]
    masks=defaultdict(set)
    for z in range(1,q):
      for k in range(1,19):
        if (z,k) > ((-z)%q,19-k):continue # simultaneous sign reversal
        mask=0
        for i,a in enumerate(A):
          bad=[j for j in range(19) if min((19*z*a+k*j*q)%(19*q),(-19*z*a-k*j*q)%(19*q))<q]
          if len(bad)!=2 or any(j in (0,1,18) for j in bad):break
          for j in bad:mask|=1<<(16*i+j-2)
        else:masks[mask].add((z,k))
    adj=[[] for _ in range(16*len(A))]
    for m in sorted(masks):
      for i in range(len(adj)):
       if m>>i&1:adj[i].append(m)
    covers=[]
    def dfs(left,used):
      if not left:covers.append(used);return
      i=(left&-left).bit_length()-1
      for m in adj[i]:
       if m&left==m:dfs(left^m,used+[m])
    dfs((1<<len(adj))-1,[])
    primes=[p for p in (2,3,5,7,11,13,17,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97) if q%p]
    cnt=Counter(); valpatterns=set(); surviving=[]
    M=19*q
    times=[(a,j) for a in A if gcd(a,q)==1 for j in (-1,1)]
    tables={p:[sum(min((x*p+j*M)%(M*p),(-x*p-j*M)%(M*p))<q*p for j in range(p)) for x in range(M)] for p in primes}
    for c in covers:
      for zs in product(*(sorted(masks[m]) for m in c)):
        orders=[q//gcd(q,z) for z,k in zs]
        if lcm(r,*orders)!=q:continue
        cnt['primitive']+=1
        phases=[[(q*j)%M,(-q*j)%M,(M//r*a)%M]+[(19*z*a+k*j*q)%M for z,k in zs] for a,j in times]
        assert all(all(min(x,M-x)>=q for x in ph) for ph in phases)
        ok=True; allowed={}
        for p in primes:
          vectors=[[tables[p][x] for x in ph] for ph in phases]
          sums=[sum(v) for v in vectors]
          if p<19:
            possible=[i for i in range(11) if all(s-v[i]>=p-1 for s,v in zip(sums,vectors))]
            # At least one speed is divisible by p*r^a<=18. Known
            # r-valuations of nonaligned speeds and pivot are exact.
            power=1
            while power*r*p<=18:power*=r
            known=[q,q,q//r]+[q//e for e in orders]
            possible=[i for i in possible if i<2 or known[i]%power==0]
          else:possible=[-1] if all(s>=p-1 for s in sums) else []
          if not possible:
            cnt[f'excluded_first_{p}']+=1;ok=False;break
          allowed[p]=possible
        if ok:
          cnt['survive']+=1;valpatterns.add(tuple(sorted(orders)))
          surviving.append({'types':zs,'possible_divisible_indices':allowed})
    return dict(q=q,r=r,mask_covers=len(covers),type_count=sum(map(len,masks.values())),lifted_count=sum(prod(len(masks[m]) for m in c) for c in covers),counts=dict(cnt),order_patterns=sorted(valpatterns),surviving=surviving)
rows19=[test(q,r) for q,r in [(2,2),(3,3),(4,2),(8,2),(9,3),(16,2)]]
assert [x['q'] for x in rows19 if x['counts'].get('survive')]==[2,4,8,9,16]

# LRC20: divisor descent for common divisors of three or more speeds.
b=F(13,125); beta=b/2
assert beta<F(1,19)
def ceil(x):return -(-x.numerator//x.denominator)
rows20=[]
for m in range(1,10):
    slack=1-m*b;assert slack>0
    cap=(m/slack).__floor__()
    orders=[l for l in range(2,cap+1) if F(m*ceil(b*l),l)>=1]
    rows20.append({'outside':m,'cutoff':cap,'max_order':max(orders,default=1),'orders':orders})
G3=prod(x['max_order'] for x in rows20)
# Also restrict possible shared prime factors by the first-level p-grid.
prime_cap=rows20[-1]['cutoff']
primes=[p for p in range(2,prime_cap+1) if all(p%d for d in range(2,isqrt(p)+1))]
possible_primes=[p for p in primes if 9*ceil(b*p)>=p]

# Pair modular relation in residual 12-frequency core if d divides two and
# all outside orders >=5000. Use the same smoothing as pass18.
cut=5000
threshold=(10*(b+F(1,cut))-1)/9
assert threshold>0
assert F(157,50)-F(22,7)**3/(6*30**2)>F(313,100)
def mass(n,k):
 D=k*(n-1);p=2*k
 return F(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1) for j in range(D//n+1)),n**p)
def eps(n,k,h):
 p=2*k
 return (2*h*(F(313,100)*n*h)**(-p)/(p-1)+2*F(1,30)*(F(2*n,30))**(-p)/(p-1))/mass(n,k)
best=None; tested=0
for j in range(360,501,5):
 a=F(j,10000);h=beta-a
 if not 0<h<F(1,30) or (2*a)**2<=threshold:continue
 for k in range(1,9):
  lim=min(400,best[0]//k+1 if best else 400)
  for n in range(2,lim+1):
   if F(313,100)*n*h<=1:continue
   tested+=1;e=eps(n,k,h)
   if e>=1:continue
   L=((2*a)**2-e)/(1-e)
   if L>threshold:
    candidate=(k*(n-1),n,k,a,e,L)
    if best is None or candidate<best:best=candidate
    break
assert best
D,n,k,a,e,L=best
assert D<cut and 1-10*(b+F(1,cut))+9*L>0
# Conditional rank 12 using the explicitly external 12-speed bound 1/13.
def cheb(h,N):
 S=10**14;C=1-F(157,50)**2*h*h/2+F(22,7)**4*h**4/24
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
 def m(d):return h*sum(powlo(l,2*d) for l in ls)/(64*S)
 lo,hi=0,1
 while m(hi)<=N:hi*=2
 while hi-lo>1:
  mid=(hi+lo)//2
  if m(mid)>N:hi=mid
  else:lo=mid
 assert m(hi)>N
 return dict(D=hi,h=str(h),mass_lower=str(m(hi)),mass_approx=float(m(hi)))
result={'LRC19':{'rows':rows19,'remaining_q':[x['q'] for x in rows19 if x['counts'].get('survive')],'total_primitive_lifts':sum(x['counts'].get('primitive',0) for x in rows19),'total_surviving_lifts':sum(x['counts'].get('survive',0) for x in rows19)},'LRC20':{'triple_gcd_bound':G3,'descent':rows20,'possible_shared_primes_for_three':possible_primes,'modular_pair':{'D':D,'coefficient_cap':D*D,'n':n,'k':k,'a':str(a),'eps':str(e),'pair_overlap_lower':str(L),'fibre_good_lower':str(1-10*(b+F(1,cut))+9*L),'fibre_good_approx':float(1-10*(b+F(1,cut))+9*L),'parameter_checks':tested},'conditional_rank12':cheb(F(1,13)-F(1,20),19)},'status':'PASS'}
print(json.dumps(result,indent=2))
