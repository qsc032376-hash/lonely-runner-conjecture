from fractions import Fraction as Q
from math import comb, isqrt
from functools import lru_cache
import json
b=Q(13,125); h=b/2-Q(1,20); T=Q(115,192)
assert 0<b<Q(1,6) and 9*b<1
B=lambda N,t:sum((-1)**j*comb(N,j)*b**j for j in range(t+1))
T3=Q(3,4)*b*b
c=1-Q(40,13)*b
assert c>0 and c*T3>b**3 and 1-11*b<0
rows={
'affine_rank2_11_simple':1-11*b+Q(29,2)*b*b,
'affine_rank3_13_simple':B(13,3)-26*(c*T3-b**3),
'affine_rank3_13_parallel':B(13,3)+(1-11*b)*(b-b*b)-18*(T3-b**3),
'affine_rank4_14_simple':B(14,3)-4*(T3-b**3),
'affine_rank3_12_triple_independent':B(12,3),
'affine_rank4_13_triple_independent':B(13,3),
}
N=16; f=comb(N,3)//4
assert 1-(N-4)*b<0 and T>b
rows['rank5_simple_girth4']=B(N,5)-(2*comb(N,4)//5)*(T*b**4-b**5)+f*(1-(N-4)*b)*(b**3/2-b**4)
assert all(v>0 for v in rows.values())
# Check the pointwise modified Bonferroni inequality at 13 events.
for k in range(14):assert sum((-1)**j*comb(k,j) for j in range(4))+Q(4,13)*comb(k,4)<=int(k==0)
# Verify the existing centered Chebyshev certificate at D=868.
S=10**14; cells=32; D=868
C=1-Q(157,50)**2*h*h/2+Q(22,7)**4*h**4/24
assert 0<C<1
ls=[]
for i in range(1,cells+1):
 x=h*i/cells; y=(1-Q(22,7)**2*x*x/2)/C
 if y>1:ls.append((S*y).__floor__()+isqrt((S*S*(y*y-1)).__floor__()))
def powlo(l,e):
 v=S
 while e:
  if e&1:v=v*l//S
  e//=2
  if e:l=l*l//S
 return v
mass=h*sum(powlo(l,2*D) for l in ls)/(2*cells*S)
assert mass>19
# LRC19: necessary matching relaxation on F_19 minus {0,+1,-1}.
p=19; vertices=tuple(range(2,18)); full=(1<<16)-1
powers=[9**i for i in range(9)]
length=lambda x,y:min((x-y)%p,(y-x)%p)
# At the common zero of the aligned pair, nonaligned phase is a/q, 1<=a<q.
# The two bad integer phase-grid offsets are r,r+1, r=floor(-19*a/q).
def graph(q):
 edges=set()
 for a in range(1,q):
  r=(-p*a)//q
  if (p*a)%q==0:continue # q coprime to 19 in the intended use
  for scale in range(1,p):
   x,y=sorted(((r*scale)%p,((r+1)*scale)%p))
   if x in vertices and y in vertices:edges.add((x,y))
 return edges

def catalogue(edges):
 adj=[[] for _ in vertices]
 for x,y in sorted(edges):
  i,j=x-2,y-2;adj[i].append((j,powers[length(x,y)-1]))
 @lru_cache(None)
 def count(mask):
  if not mask:return 1
  i=(mask&-mask).bit_length()-1; mask^=1<<i
  return sum(count(mask^(1<<j)) for j,c in adj[i] if mask&(1<<j))
 @lru_cache(None)
 def hist(mask):
  if not mask:return frozenset([0])
  i=(mask&-mask).bit_length()-1;mask^=1<<i
  return frozenset(z+c for j,c in adj[i] if mask&(1<<j) for z in hist(mask^(1<<j)))
 codes=hist(full); n=count(full)
 assert len(codes)<=n
 return n,codes

def digits(c):return [(c//9**i)%9 for i in range(9)]
all_edges={(x,y) for x in vertices for y in vertices if x<y}
all_count,all_hist=catalogue(all_edges)
assert all_count==2027025 and len(all_hist)==12731
outq=[]
for q in range(2,19):
 edges=graph(q);n,codes=catalogue(edges)
 assert codes<=all_hist and all(sum(digits(c))==8 for c in codes)
 outq.append({'q':q,'edges':len(edges),'matchings':n,'histograms':len(codes),'excluded_of_previous_feasible':len(all_hist-codes),'histogram_list':[digits(c) for c in sorted(codes)] if len(codes)<=100 else None})
assert outq[0]['histogram_list']==[[1,0,1,1,1,1,1,1,1]]
assert graph(20)==all_edges
out={'LRC19':{'unrestricted_matchings':all_count,'unrestricted_histograms':len(all_hist),'small_q':outq,'large_q_relaxation_complete':True},'LRC20':{'cutoff':D,'b':str(b),'mass_lower':str(mass),'bounds':{key:{'exact':str(v),'approx':float(v)} for key,v in rows.items()},'remaining_dimensions':[1,2,3,4],'d4_simple_required':True,'d3_no_triple_parallel_class':True},'status':'PASS'}
print(json.dumps(out,indent=2))
