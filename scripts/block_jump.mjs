// Exact circular-gap compression; no floating-point decisions.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function reduce(a,b){let g=gcd(a,b);return [a/g,b/g]}
const cmp=(x,y)=>x[0]*y[1]-y[0]*x[1];
function clusterEnd(W,a,b,N){
 const base=W[0],P=W.map(v=>({r:v-base,x:((v-base)*a)%b}));
 P.sort((u,v)=>u.x<v.x?-1:u.x>v.x?1:u.r<v.r?-1:u.r>v.r?1:0);
 let duration=[1n,1n];
 for(let i=0;i<P.length;i++){
  const u=P[i],v=P[(i+1)%P.length],g=v.x-u.x+(i===P.length-1?b:0n),s=v.r-u.r;
  // Need 0<=gap<2/N on the OPEN interval immediately to the right.
  if(N*g>2n*b || (N*g===2n*b&&s>=0n) || (g===0n&&s<0n))return null;
  let limit=null;
  if(s>0n)limit=[2n*b-N*g,N*b*s];
  if(s<0n)limit=[g,b*(-s)];
  if(limit&&cmp(limit,duration)<0n)duration=limit;
 }
 if(duration[0]<=0n)return null;
 return reduce(a*duration[1]+b*duration[0],b*duration[1]);
}
function solve(input,budget=100000,N=20n,compress=true){
 const V=[...new Set(input)].sort((a,b)=>a<b?-1:a>b?1:0);
 if(!V.length||V.some(v=>v<=0n)||N<2n)throw Error("invalid input");
 let a=0n,b=1n,jumps=0,blocks=0;
 while(2n*a<=b){
  let next=null;
  for(const v of V){
   let z=v*a,k=z/b,r=z%b,num;
   if(N*r<b)num=N*k+1n;
   else if(N*(b-r)<b)num=N*(k+1n)+1n;
   else continue;
   const t=[num,N*v];if(!next||cmp(t,next)>0n)next=t;
  }
  if(!next)return {status:"PASS",time:a+"/"+b,jumps,blocks};
  if(jumps===budget)return {status:"UNKNOWN",jumps,blocks};
  if(compress){
   // Every suffix is a legitimate subset; this is a heuristic choice only.
   for(let i=0;i<V.length;i++){
    if(BigInt(V.length-i)*2n<=N)break;
    let end=clusterEnd(V.slice(i),a,b,N);
    if(end&&cmp(end,next)>0n){next=end;blocks++;}
   }
  }
  if(cmp(next,[a,b])<=0n)throw Error("nonprogress");
  [a,b]=reduce(...next);jumps++;
 }
 return {status:"EMPTY_EXACT",jumps,blocks};
}
function demo(){
 const R=Array.from({length:19},(_,i)=>i).filter(i=>i!==9).map(i=>i===8?28:i);
 const rows=[];
 for(const n of [0n,1n,10n,100n,1000n,10n**20n]){
  const Q=20n*(19n*n+11n),V=[1n,...R.map(r=>Q+BigInt(r))];
  const compressed=solve(V,1000),baseline=solve(V,250000,20n,false);
  if(compressed.status!=="PASS")throw Error("compressed fixture not solved");
  const [a,b]=compressed.time.split("/").map(BigInt);
  if(!V.every(v=>{let r=v*a%b;return 20n*(r<b-r?r:b-r)>=b}))throw Error("bad witness");
  if(baseline.status==="PASS"&&baseline.time!==compressed.time)throw Error("earliest witness mismatch");
  rows.push({Q:String(Q),baseline,compressed});
 }
 // Exhaustive small-N differential test includes genuine empty cases.
 let checked=0,empty=0;
 for(let N=3n;N<=7n;N++)for(let mask=1;mask<256;mask++){
  const V=Array.from({length:8},(_,i)=>i+1).filter((v,i)=>mask&(1<<i)).map(BigInt);
  const a=solve(V,100000,N,false),b=solve(V,100000,N,true);
  if(a.status!==b.status||a.time!==b.time)throw Error("differential mismatch");
  checked++;if(a.status==="EMPTY_EXACT")empty++;
 }
 return {rows,differential_cases:checked,empty_cases:empty,scope:"Algorithm tests only; no unbounded LRC proof"};
}
const args=process.argv.slice(2);console.log(JSON.stringify(args[0]==="--demo"?demo():solve(args.map(BigInt)),null,2));
