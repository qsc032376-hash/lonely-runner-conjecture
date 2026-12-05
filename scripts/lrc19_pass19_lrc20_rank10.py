from fractions import Fraction as Q
from math import comb,prod,isqrt
import json
# 19: use existing independent profile and pass11 classification at D0.
profile=[9,12,32,54,87,104,147,288,852,12298]
B=10**5*prod(profile); n=38*B; k=128; D19=k*(n-1)
assert D19>=79996 and 72*n<2**k
# 20: certify a good point for every configuration of nullity <=9,
# and exclude nullity-ten cores of rank >=3. b = enlarged full bad arc.
b=Q(101,1000); q0=Q(1,10); h=b/2-Q(1,20)
assert 9*b<1 and b<Q(1,6)
# Pair overlap >=1/190: reduced largest m<=19 central interval; m>=20 grid.
assert Q(2,3)*q0*q0>=Q(1,190)
Bf=lambda N,t:sum((-1)**j*comb(N,j)*b**j for j in range(t+1))
rows={ 'peel':1-9*b, 'null9_rank1':1-10*b+9*Q(1,190), 'null9_rank2':1-11*b+Q(29,2)*b*b }
for d in range(3,11):rows[f'null9_uniform_{d}']=Bf(d+9,3 if d<5 else 5)
T=Q(3,4)*b*b
for d in range(3,10):rows[f'null10_uniform_{d}']=Bf(d+10,3 if d<5 else 5)
F=lambda N:Bf(N,5)-(comb(N,4)//5)*(b**4-b**5)
for d in range(5,10):rows[f'null10_girth_ge5_{d}']=F(d+10)
for d in range(4,10):
 for g in range(2,min(d,4)+1):
  z=d+2-g
  if (d,g) in [(4,3),(4,4),(5,4),(6,4)]:continue
  assert z>=4
  rows[f'delete_{d}_{g}']=(Bf(d+9,3) if z==4 else F(d+9) if z==5 else Bf(d+9,5))-b
for d in (5,6):
 N=d+10; c=1-(N-4)*b; assert c<0
 rows[f'grouped_{d}_4']=Bf(N,5)+(comb(N,3)//4)*c*(b**3-b**4)-(comb(N,4)//5)*(b**4-b**5)
rows['d4_g3']=Bf(14,3)-4*(T-b**3)
rows['d4_g4']=Bf(14,3)
assert 1-11*b<0
rows['d3_parallel']=Bf(13,3)+(1-11*b)*(b-b*b)-18*(T-b**3)
c=1-Q(40,13)*b;assert c>0 and c*T>b**3
rows['d3_simple']=Bf(13,3)-26*(c*T-b**3)
assert all(v>0 for v in rows.values()),[(k,v) for k,v in rows.items() if v<=0]
# Centered transfer: select a positive Fourier kernel with explicit rational mass.
# Lower bound Z>=2^-k/(4n), E<=(2nh)^(-2k).
best=None; tested=0
for kk in range(1,81):
 for nn in range(2,10000):
  dd=kk*(nn-1)
  if best and dd>=best[0]:break
  if 2*nn*h<=1:continue
  tested+=1
  if 4*19*nn*2**kk < (2*nn*h)**(2*kk):best=(dd,nn,kk);break
assert best
D20,n20,k20=best
assert 4*19*n20*2**k20 < (2*n20*h)**(2*k20)
# Check folded residue pigeonhole: 9 classes, 10 or 11 objects -> at least one count <=1.
assert 2*9>11
out={'19':{'profile':profile,'B':str(B),'h':str(Q(1,n)),'n':str(n),'k':k,'D':str(D19),'proof_ratio_upper':float(Q(72*n,2**k)),'scope':'If r(D)=10 and one-dimensional core, exactly one normalized frequency divisible by 19, not the largest; prior s19 cap required.'},'20':{'D':D20,'n':n20,'k':k20,'h':str(h),'b':str(b),'tests':tested,'positive_case_count':len(rows),'case_bounds':{key:str(val) for key,val in rows.items()},'min_bound':str(min(rows.values())),'scope':'r(D)>=10; if rank=10, single nullity-ten core rank 1 or 2, all other coordinates coloops, proper flats nullity<=1.'},'status':'PASS'}
print(json.dumps(out,indent=2))
