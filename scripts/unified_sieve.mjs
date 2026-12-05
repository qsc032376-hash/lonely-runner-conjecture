// Unified witness sieve for 19 positive integer speeds at threshold 1/20.
// Run: node scripts/unified_sieve.mjs --demo
// Or: node scripts/unified_sieve.mjs <19 distinct positive integers>
// Every PASS carries an exact rational witness for the original input.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function reduce(a,b){const g=gcd(a,b);return [a/g,b/g]}
function good(V,a,b,N=20n){
 return V.every(v=>{const x=(a*v%b+b)%b;return N*(x<b-x?x:b-x)>=b});
}
function grid(V,max=80,N=20n){
 for(let q=2;q<=max;q++)for(let a=1;a<=Math.floor(q/2);a++)
  if(good(V,BigInt(a),BigInt(q),N))return reduce(BigInt(a),BigInt(q));
 return null;
}
function exact(V,budget=100000,N=20n){
 // Every nonempty intersection has a left endpoint of an allowed interval.
 // Symmetry t -> 1-t is NOT used to discard endpoints.
 let visited=0;
 for(const v of V)for(let j=0n;j<v;j++){
  if(visited===budget)return {status:"UNKNOWN",visited};
  visited++;
  const a=N*j+1n,b=N*v;
  if(good(V,a,b,N))return {status:"PASS",time:reduce(a,b),visited};
 }
 return {status:"EMPTY_EXACT",visited};
}
function sieve(input,{gridMax=80,shiftMax=100,baseBudget=2000,exactBudget=100000}={}){
 if(input.length!==19||input.some(v=>typeof v!=="bigint"||v<=0n)||new Set(input).size!==19)throw Error("expected 19 distinct positive integers");
 for(const x of [gridMax,shiftMax,baseBudget,exactBudget])if(!Number.isSafeInteger(x)||x<0)throw Error("invalid budget");
 const g=input.reduce(gcd),V=input.map(v=>v/g).sort((a,b)=>a<b?-1:a>b?1:0);
 function finish(stage,time,extra={}){
  const [a,b]=reduce(time[0],time[1]*g);
  if(!good(input,a,b))throw Error("invalid witness");
  return {status:"PASS",stage,time:a+"/"+b,...extra};
 }
 for(let d=2n;d<=20n;d++)if(V.every(v=>v%d!==0n))return finish("small_denominator",[1n,d]);
 if(V[18]<=19n*V[0])return finish("speed_ratio",[1n,V[0]+V[18]]);
 let t=grid(V,gridMax);if(t)return finish("modular_grid",t);
 // Composite shifts with explicit base witnesses; no smaller-runner premise.
 for(let d=2n;d<=BigInt(shiftMax);d++){
  const W=V.filter(v=>v%d===0n),E=V.filter(v=>v%d!==0n);
  if(!W.length||!E.length)continue;
  const cost=E.reduce((s,v)=>{const h=gcd(v,d);return s+h*((d/h+9n)/10n)},0n);
  if(cost>=d)continue;
  const U=W.map(v=>v/d),uMin=U[0],uMax=U[U.length-1];
  let base=uMax<=19n*uMin?[1n,uMin+uMax]:grid(U,20);
  if(!base){const x=exact(U,baseBudget);if(x.status==="PASS")base=x.time;}
  if(!base)continue;
  const [a,b]=base;
  for(let j=0n;j<d;j++)if(good(V,a+j*b,b*d))return finish("composite_shift",[a+j*b,b*d],{divisor:String(d)});
  throw Error("shift lemma violation");
 }
 // Separated-block criterion using explicitly verified base margins.
 for(let m=18;m>=10;m--){
  const U=V.slice(0,m),E=V.slice(m),M=U[m-1],n=BigInt(m+1);
  const base=grid(U,20,n);if(!base)continue;
  const radA=20n-n,radB=20n*n*M;
  let sA=0n,sB=1n;
  for(const v of E){const t=reduce(sA*v+sB,sB*v);[sA,sB]=t;}
  // (9/100) sum 1/v < (1-r/10)*2*radius
  if(9n*sA*radB>=20n*(10n-BigInt(E.length))*radA*sB)continue;
  const [a,b]=base;
  const lo=reduce(a*radB-radA*b,b*radB),hi=reduce(a*radB+radA*b,b*radB);
  if(good(V,...lo))return finish("separated_block",lo);
  const floor=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y);
  let visited=0,limited=false;
  outer:for(const v of E)for(let j=floor(v*lo[0],lo[1])-1n;;j++){
    const x=20n*j+1n,y=20n*v;
    if(x*hi[1]>hi[0]*y)break;
    if(x*lo[1]<lo[0]*y)continue;
    if(visited++>=baseBudget){limited=true;break outer;}
    if(good(V,x,y))return finish("separated_block",[x,y],{base_count:m});
  }
  if(!limited)throw Error("separated block lemma violation");
 }
 const r=exact(V,exactBudget);
 return r.status==="PASS"?finish("exact_endpoint",r.time,{visited:r.visited}):r;
}
function demo(){
 const fixtures=[[1,20,40,60,80,100,120,140,160,180,200,220,461,921,1381,1841,2301,2761,3221],[1,20,40,60,80,100,120,140,160,180,200,220,240,260,280,581,1161,1741,2321],[1,20,40,60,80,100,120,140,160,180,200,220,240,260,280,300,621,1241,1861],[1,20,40,60,80,100,120,140,160,180,200,220,240,260,280,300,320,340,360],[1,20,60,80,140,200,220,240,260,320,360,821,1641,2461,3281,4101,4921,5741,6561],[1,20,60,80,100,140,160,180,200,220,240,260,280,861,1721,2581,3441,4301,5161],[1,20,40,60,100,160,180,220,240,260,280,300,400,941,1881,2821,3761,4701,5641],[1,20,80,120,140,180,200,220,260,300,320,340,480,500,1061,2121,3181,4241,5301],[1,20,60,80,100,180,200,220,240,280,300,320,340,380,460,520,1181,2361,3541],[1,20,80,100,140,160,180,200,220,240,320,380,520,1221,2441,3661,4881,6101,7321],[1,20,40,100,140,180,220,240,260,320,500,580,600,1341,2681,4021,5361,6701,8041],[1,20,60,80,100,140,160,180,220,240,260,280,340,460,600,1421,2841,4261,5681],[1,20,40,60,80,100,140,180,200,220,240,260,280,300,320,340,380,1461,2921],[1,20,80,100,120,200,220,260,300,320,380,420,540,560,620,700,720,1581,3161]];
 let seed=12345;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 const cases=[];
 for(let i=0;i<100;i++){
  let s=new Set();while(s.size<19)s.add(1+rnd(1000));
  cases.push({family:"random_1000",V:[...s].map(BigInt)});
 }
 for(let i=0;i<100;i++){
  let s=new Set([232792560]);while(s.size<19)s.add(1+rnd(10000));
  cases.push({family:"forced_small_divisors",V:[...s].map(BigInt)});
 }
 for(let i=0;i<100;i++){
  let s=new Set([1]);while(s.size<19)s.add(60*(1+rnd(19)));
  cases.push({family:"divisible_cluster",V:[...s].map(BigInt)});
 }
 for(const V of fixtures)cases.push({family:"prior_grid_obstruction",V:V.map(BigInt)});
 const tight=Array.from({length:19},(_,i)=>BigInt(i+1));
 cases.push({family:"tight",V:tight});
 cases.push({family:"scaled_tight",V:tight.map(v=>v*100000000000000000000n)});
 // Grid disabled: exercise complete fallback with nonempty and empty budgets.
 const force=tight.map(v=>v+20n);
 const fallback=exact(force,100000),timeout=exact(force,0),negative=exact([1n,2n,3n],100,3n);
 if(fallback.status!=="PASS"||!good(force,...fallback.time)||timeout.status!=="UNKNOWN"||negative.status!=="EMPTY_EXACT")throw Error("fallback regression");
 const W=[1n,...Array.from({length:17},(_,i)=>60n*BigInt(i+1)),232792560n];
 const X=[...Array.from({length:18},(_,i)=>BigInt(i+1)),232792560n];
 const shiftTest=sieve(W,{gridMax:0,shiftMax:100,exactBudget:0});
 const blockTest=sieve(X,{gridMax:0,shiftMax:0,exactBudget:0});
 if(shiftTest.stage!=="composite_shift"||blockTest.stage!=="separated_block")throw Error("stage regression "+JSON.stringify({shiftTest,blockTest}));
 const families={};const stages={};let checked=0;
 for(const {family,V} of cases){
  const r=sieve(V);const f=families[family]??={total:0,pass:0,unknown:0,empty:0,stages:{}};
  f.total++;if(r.status==="PASS"){
   f.pass++;checked++;stages[r.stage]=(stages[r.stage]??0)+1;f.stages[r.stage]=(f.stages[r.stage]??0)+1;
  }else if(r.status==="UNKNOWN")f.unknown++;else f.empty++;
 }
 return {total:cases.length,verified:checked,stages,families,regression:{fallback:fallback.status,budget_zero:timeout.status,artificial_N3_empty:negative.status,forced_shift:shiftTest,forced_block:blockTest},scope:"Deterministic examples only; no complete LRC proof"};
}
const args=process.argv.slice(2);
console.log(JSON.stringify(args[0]==="--demo"?demo():sieve(args.map(BigInt)),null,2));
