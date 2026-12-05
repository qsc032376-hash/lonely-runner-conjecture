// Exact interval-measure certificate for separated blocks, N=20.
// Inputs: integer speeds and rational center a/b with known margin c/d.
// Uses integer arithmetic; no floating-point decisions.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function frac(a,b){let g=gcd(a<0n?-a:a,b);return [a/g,b/g]}
function add([a,b],[c,d]){return frac(a*d+b*c,b*d)}
function cmp([a,b],[c,d]){return a*d-c*b}
function good(v,a,b,c=1n,d=20n){let r=((v*a%b)+b)%b;return d*(r<b-r?r:b-r)>=c*b}
function criterion(U,E,a,b,c,d){
 if(!U.length||!E.length||d<=0n||b<=0n||20n*c<=d||!U.every(v=>good(v,a,b,c,d)))return false;
 const M=U.reduce((x,y)=>x>y?x:y);
 // L=2(alpha-1/20)/M. Bound on each forbidden fraction:
 // (1/10)L + 9/(100v), using periodic discrepancy.
 const L=frac(20n*c-d,10n*d*M);
 let sum=[0n,1n];for(const v of E)sum=add(sum,[9n,100n*v]);
 return cmp(sum,frac((10n-BigInt(E.length))*L[0],10n*L[1]))<0n;
}
function witness(U,E,a,b,c,d){
 if(!criterion(U,E,a,b,c,d))return null;
 const M=U.reduce((x,y)=>x>y?x:y), radius=frac(20n*c-d,20n*d*M);
 const lo=add([a,b],[-radius[0],radius[1]]),hi=add([a,b],radius),V=[...U,...E];
 if(V.every(v=>good(v,...lo)))return lo;
 // Scan right endpoints of forbidden intervals for each added speed.
 function floor(a,b){return a>=0n?a/b:-((-a+b-1n)/b)}
 for(const v of E){
  let j=floor(v*lo[0],lo[1])-1n;
  for(;;j++){
   const t=frac(20n*j+1n,20n*v);
   if(cmp(t,hi)>0n)break;
   if(cmp(t,lo)>=0n&&V.every(w=>good(w,...t)))return t;
  }
 }
 throw Error("certified interval failed");
}
let tested=0,certified=0;const rows=[];
for(let m=10;m<=18;m++){
 let hit=0;
 for(let gap=1;gap<=100;gap++){
  const U=Array.from({length:m},(_,i)=>BigInt(i+1)), E=Array.from({length:19-m},(_,i)=>BigInt(m*gap+i+1));
  const t=witness(U,E,1n,BigInt(m+1),1n,BigInt(m+1));
  tested++;if(t){hit++;certified++}
 }
 rows.push({base_count:m,extra_count:19-m,tested:100,certified:hit});
}
console.log(JSON.stringify({tested,certified,not_certified:tested-certified,rows,scope:"Structured deterministic instances only; not a general LRC proof"},null,2));
