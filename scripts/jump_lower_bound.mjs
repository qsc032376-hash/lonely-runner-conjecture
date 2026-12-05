// Exact monotone forbidden-interval jump search, using BigInt throughout.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function reduce(a,b){let g=gcd(a,b);return [a/g,b/g]}
function jump(V,budget=100000,N=20n){
 if(!V.length||V.some(v=>typeof v!=="bigint"||v<=0n)||N<2n||!Number.isSafeInteger(budget)||budget<0)throw Error("invalid input");
 let a=0n,b=1n,jumps=0;
 while(2n*a<=b){
  let next=null;
  for(const v of V){
   const z=v*a,k=z/b,r=z%b;
   let num;
   if(N*r<b)num=N*k+1n;
   else if(N*(b-r)<b)num=N*(k+1n)+1n;
   else continue;
   const den=N*v;
   if(num*b<=a*den)throw Error("nonprogress");
   if(!next||num*next[1]>next[0]*den)next=[num,den];
  }
  if(!next)return {status:"PASS",time:a+"/"+b,jumps};
  if(jumps===budget)return {status:"UNKNOWN",jumps};
  [a,b]=reduce(...next);jumps++;
 }
 return {status:"EMPTY_EXACT",jumps};
}

// Reproduces the original jump implementation above, with a new fixture family.
const offsets=Array.from({length:19},(_,i)=>i).filter(i=>i!==9).map(i=>i===8?28:i);
const rows=[];
for(const n of [0n,1n,10n,100n,1000n]){
 const Q=20n*(19n*n+11n),V=[1n,...offsets.map(r=>Q+BigInt(r))];
 if(V.length!==19||new Set(V).size!==19||!V.every(v=>v%19n!==0n))throw Error("witness at 1/19 fails");
 const result=jump(V,250000),lower=Q/100n+2n;
 if(result.status!=="PASS")throw Error("unexpected budget exhaustion on fixture");
 if(BigInt(result.jumps)<lower)throw Error("lower bound fails");
 const [a,b]=result.time.split("/").map(BigInt);
 if(!V.every(v=>{let r=v*a%b;return 20n*(r<b-r?r:b-r)>=b}))throw Error("bad witness");
 rows.push({Q:String(Q),lower_bound:String(lower),explicit_witness:"1/19",...result});
}
console.log(JSON.stringify({rows,scope:"Lower bound for original monotone jump algorithm only; all fixtures have a simple witness at 1/19"},null,2));
