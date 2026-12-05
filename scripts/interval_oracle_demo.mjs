// Independent closed-interval intersection oracle for small fixtures.
// No import from unified_sieve.mjs.
const cmp=([a,b],[c,d])=>a*d-c*b;
function intersection(V,N){
 let I=[[[0n,1n],[1n,1n]]];
 for(const v of V){
  let J=[];for(let j=0n;j<v;j++)J.push([[N*j+1n,N*v],[N*(j+1n)-1n,N*v]]);
  let out=[],i=0,k=0;
  while(i<I.length&&k<J.length){
   let [a,b]=I[i],[c,d]=J[k];
   let lo=cmp(a,c)>=0n?a:c,hi=cmp(b,d)<=0n?b:d;
   if(cmp(lo,hi)<=0n)out.push([lo,hi]);
   if(cmp(b,d)<0n)i++;else k++;
  }
  I=out;if(!I.length)break;
 }
 return I;
}
let seed=98765;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let count=0;
for(let j=0;j<100;j++){
 const V=new Set();while(V.size<19)V.add(1+rnd(1000));
 const I=intersection([...V].map(BigInt),20n);
 if(!I.length)throw Error("unexpected empty intersection");
 count++;
}
const tight=intersection(Array.from({length:19},(_,i)=>BigInt(i+1)),20n);
if(tight.length!==8||tight.some(([a,b])=>cmp(a,b)!==0n))throw Error("tight boundary failure");
if(intersection([1n,2n,3n],3n).length)throw Error("negative control failure");
console.log(JSON.stringify({random_positive_cases:count,tight_isolated_witnesses:tight.length,artificial_negative_control:"PASS",scope:"Independent interval intersection on bounded test fixtures; no general proof"},null,2));
