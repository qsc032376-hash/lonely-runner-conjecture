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
function lcm(a,b){return a/gcd(a,b)*b}
function family(Q,c){return [1n,Q,...Array.from({length:17},(_,i)=>BigInt(i+1)*Q+c)]}
function verify(V,t,N=20n){const [a,b]=t.split("/").map(BigInt);return V.every(v=>{let r=v*a%b;return N*(r<b-r?r:b-r)>=b})}
function experiment(){
 let Q=1n;for(let d=2n;d<=100n;d++)Q=lcm(Q,d);
 let rows=[];
 for(let scale of [1n,10n,1000000000000n,10n**50n]){
  for(let c of [1n,101n,181n]){
   let V=family(Q*scale,c), result=jump(V,10);
   if(result.status!=="PASS"||!verify(V,result.time))throw Error("witness regression");
   rows.push({Q:String(Q*scale),c:String(c),max_speed:String(V[18]),...result});
  }
 }
 let tight=jump(Array.from({length:19},(_,i)=>BigInt(i+1)),10);
 let negative=jump([1n,2n,3n],100,3n),timeout=jump([1n],0);
 if(tight.status!=="PASS"||tight.time!=="1/20"||negative.status!=="EMPTY_EXACT"||timeout.status!=="UNKNOWN")throw Error("boundary regression");
 return {rows,tight,negative,timeout};
}
const args=process.argv.slice(2);
console.log(JSON.stringify(args[0]==="--demo"?experiment():jump(args.map(BigInt)),null,2));
