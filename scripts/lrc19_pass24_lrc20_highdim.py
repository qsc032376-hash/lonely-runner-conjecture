from fractions import Fraction as Q
from math import comb,prod,isqrt
from itertools import combinations
import json
# 19: critical grid, normalize the two uncovered slots to +/-1.
p=19
vertices=list(range(2,18))
assert set(vertices)==set(range(p))-{0,1,18}
lengths=[[min((x-y)%p,(y-x)%p) for y in vertices] for x in vertices]
counts=set(); leaves=0
powers=[0]+[9**i for i in range(9)]
full=(1<<16)-1
def visit(mask,code):
 global leaves
 if not mask:
  leaves+=1;counts.add(code);return
 i=(mask&-mask).bit_length()-1
 mask ^=1<<i
 rest=mask
 while rest:
  bit=rest&-rest; j=bit.bit_length()-1;rest^=bit
  visit(mask^bit,code+powers[lengths[i][j]])
visit(full,0)
assert leaves==prod(range(1,16,2))
def digits(code):return [(code//9**i)%9 for i in range(9)]
assert all(sum(digits(c))==8 for c in counts)
q2code=sum(powers[min(2*x%19,(-2*x)%19)] for x in range(2,10))
assert q2code in counts
assert digits(q2code)==[1,0,1,1,1,1,1,1,1]
def comps(n,k,prefix=()):
 if k==1:yield prefix+(n,);return
 for a in range(n+1):yield from comps(n-a,k-1,prefix+(a,))
excluded=[v for v in comps(8,9) if sum(a*9**i for i,a in enumerate(v)) not in counts]
assert len(counts)+len(excluded)==comb(16,8)
# 20: conditional triple-independence and grouped Bonferroni.
b=Q(13,125); h=b/2-Q(1,20); T=Q(115,192)
assert 9*b<1 and b<Q(1,6) and 5*b<1
B=lambda n,t:sum((-1)**j*comb(n,j)*b**j for j in range(t+1))
assert all(B(n,3)>0 for n in range(16))
rows=[]
for d in (6,7,8):
 N=d+11
 t,f={6:(N//3,comb(N,3)//4),7:(1,comb(N,2)//6),8:(1,N//4)}[d]
 c3=-1+(N-3)*b-comb(N-3,2)*b*b
 c4=1-(N-4)*b
 assert c3<0 and c4<0
 F=B(N,5)-(2*comb(N,4)//5)*(T*b**4-b**5)
 lower=F+t*c3*(Q(3,4)*b*b-b**3)+f*c4*(b**3/2-b**4)
 assert lower>0
 rows.append(dict(d=d,parallel_excess=0,triangles_cap=t,four_circuits_cap=f,lower=str(lower),approx=float(lower)))
N=17;w=[2]+[1]*15;e=[1]+[0]*5
for a in w:
 for j in range(5,0,-1):e[j]+=a*e[j-1]
assert all(sum(z)<=6 for z in combinations(w,4))
C=Q(sum(prod(z)*(6-sum(z)) for z in combinations(w,4)),5)
F=sum((-1)**j*e[j]*b**j for j in range(6))-C*(T*b**4-b**5/2)
f=comb(15,3)//4
lower=F+f*(1-(N-4)*b)*(b**3/2-b**4)
assert lower>0
rows.append(dict(d=6,parallel_excess=1,triangles_cap=0,four_circuits_cap=f,weighted_five_count=str(C),lower=str(lower),approx=float(lower)))
S=10**14; cells=32
C=1-Q(157,50)**2*h*h/2+Q(22,7)**4*h**4/24
assert 0<C<1
ls=[]
for i in range(1,cells+1):
 x=h*i/cells;y=(1-Q(22,7)**2*x*x/2)/C
 if y>1:ls.append((S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__()))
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
assert hi>=745 and mass(hi)>19 and mass(hi-1)<=19
out={'LRC19':{'matchings':leaves,'histograms_total':comb(16,8),'histograms_feasible':len(counts),'histograms_excluded':len(excluded),'excluded_histograms':excluded,'q2_histogram':digits(q2code)},'LRC20':{'cutoff':hi,'b':str(b),'h':str(h),'mass_lower':str(mass(hi)),'mass_approx':float(mass(hi)),'conditional_B3_min':str(min(B(n,3) for n in range(16))),'grouped_cases':rows,'remaining_dimensions':[1,2,3,4,5]},'status':'PASS'}
print(json.dumps(out,indent=2))
