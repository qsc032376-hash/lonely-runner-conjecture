from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from pathlib import Path
import json
P=Path(__file__).resolve().parent
b=F(2,19)
# Pair overlap: reduce to coprime a<c; exact interval endpoints on 19*a*c grid.
def overlap(a,c):
    D=19*a*c;E={0,D}
    for u in (a,c):
        k=D//(19*u)
        for j in range(u):
            E.add((19*j-1)*k%D);E.add((19*j+1)*k%D)
    E=sorted(E)
    return F(sum(y-x for x,y in zip(E,E[1:]) if all(19*min(u*(x+y)%(2*D),(-u*(x+y))%(2*D))<2*D for u in (a,c))),D)
C=200
pairs=sorted((overlap(a,c),a,c) for a in range(1,isqrt(C)+1) for c in range(a+1,C//a+1) if gcd(a,c)==1)
tail=b*b-F(1,3*(C+1))
# In the star centered at the smallest speed, reduced ratios are distinct.
# Every ratio beyond C has overlap >= tail by Fourier correlation.
mins=sorted([x[0] for x in pairs]+[tail]*11)
A={m:max(F(0),1-(12-m)*b+sum(mins[:11-m])) for m in range(1,10)}
def weight(m,ell):
    x=b*ell;k=x.__floor__();q=x-k
    return (k+(min(F(1),q/A[m]) if A[m] else int(q>0)))/ell
# If d has m outside speeds, sum weight(m,ell_i)>=1.
# Since weight<=b+1/ell, some ell<=m/(1-m*b).
O={m:[ell for ell in range(2,(F(m)/(1-m*b)).__floor__()+1) if m*weight(m,ell)>=1] for m in range(1,10)}
# Prime power valuation profiles; each state stores counts at valuations 0..k-1.
prime_rows=[]
for p in [x for x in range(2,max(max(v,default=1) for v in O.values())+1) if all(x%j for j in range(2,isqrt(x)+1))]:
    states=[()];k=0;counts=[];last=[];levels=[]
    while states:
        k+=1;nxt=[]
        for st in states:
            for c in range(1 if k==1 else 0,10-sum(st)):
                ns=st+(c,);m=sum(ns)
                if sum(n*weight(m,p**(k-j)) for j,n in enumerate(ns) if n)>=1:nxt.append(ns)
        counts.append(len(nxt))
        if nxt:last=nxt;levels.append(sorted({sum(s) for s in nxt}))
        states=nxt
        assert k<40
    prime_rows.append(dict(p=p,max_exponent=k-1,counts=counts,terminal_profiles=last,possible_outside_counts=levels))
D=prod(r['p']**r['max_exponent'] for r in prime_rows)
# All possible divisors of D. The universal prime support follows from the
# same descent for d=p (all outside orders p), so p>max O impossible.
divs=[1]
for r in prime_rows:
    divs=[d*r['p']**j for d in divs for j in range(r['max_exponent']+1)]
divs.sort()
# Induction S_m contains every d with at most m outsiders.
# Every outsider order l divides d and d/l has <=m-1 outsiders.
# At least one l in O[m] exists; this generates all new candidates.
S={1};first={1:0};stages=[];dp_calls=0;cut_count=0
for m in range(1,10):
    raw={e*l for e in S for l in O[m] if D%(e*l)==0}-S
    good=set();fail_lcm=0;fail_sub=0
    for d in sorted(raw):
        ds=[e for e in divs if e<=d and d%e==0]
        # For every order, descent d/l must already be allowed.
        L=[l for l in ds if l>1 and d//l in S]
        if not L:fail_lcm+=1;continue
        W={l:weight(m,l) for l in L}
        # For each proper divisor e, at least first[e] outsiders must remain.
        # If e is not in S, it needs at least m outsiders. This is necessary
        # because e divides d, hence it has at most m outsiders.
        mx=max(W.values());bad=False
        for e in ds[1:-1]:
            k=first.get(e,m)
            out=[W[l] for l in L if (d//e)%l]
            if not out or k*max(out)+(m-k)*mx<1:bad=True;break
        if bad:fail_sub+=1;continue
        # Exact maximum sum for m orders with lcm=d (repetitions allowed).
        # Scale rational weights to integers for efficient dynamic programming.
        den=lcm(*(w.denominator for w in W.values()));ww={l:int(w*den) for l,w in W.items()}
        dp={1:0};dp_calls+=1
        for _ in range(m):
            nxt={}
            for e,v in dp.items():
                for l,w in ww.items():
                    g=lcm(e,l);z=v+w
                    if z>nxt.get(g,-1):nxt[g]=z
            dp=nxt
        if dp.get(d,-1)<den:fail_lcm+=1;continue
        good.add(d)
    for d in good:first[d]=m
    S|=good
    stages.append(dict(m=m,aligned_at_least=12-m,raw_new=len(raw),excluded_subdivisor=fail_sub,excluded_lcm=fail_lcm,remaining_new=len(good),cumulative=len(S),maximum=max(S)))
    assert len(raw)==fail_sub+fail_lcm+len(good)
    print(stages[-1],flush=True)
result=dict(scope='Necessary common-divisor constraints for primitive 12-speed LRC19 obstruction',pair_tests=len(pairs),pair_minimum=str(pairs[0][0]),fourier_tail=str(tail),aligned_good_lower={str(m):str(a) for m,a in A.items()},descent_orders=O,prime_power_profiles=prime_rows,universal_multiple=D,divisor_count=len(divs),stages=stages,lcm_dp_calls=dp_calls,allowed_divisors=sorted(S),max_triple_gcd=max(S),old_bound=470292480)
(P/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print('prime powers',[(r['p'],r['max_exponent']) for r in prime_rows]);print('D',D,'divisors',len(divs),'max',max(S))
