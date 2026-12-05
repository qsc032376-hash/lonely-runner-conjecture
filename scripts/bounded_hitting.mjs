// Exact bounded LRC via hitting sets. Run: node scripts/bounded_hitting.mjs 40
// A counterexample must hit the bad-speed set of EVERY rational witness.
// Enumerating all hitting sets of size <= k rules out all k-speed counterexamples.
// All residue arithmetic below uses BigInt.
const B=Number(process.argv[2]??40), N=20n, K=19;
if(!Number.isSafeInteger(B)||B<K||B>1000)throw Error("bound must be 19..1000");
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const map=new Map();
for(let v=1;v<=B;v++)for(let j=0;j<v;j++){
 let a=N*BigInt(j)+1n,b=N*BigInt(v),g=gcd(a,b);a/=g;b/=g;
 map.set(`${a}/${b}`,[a,b]);
}
const T=[...map.values()];
const arr=T.map(([a,b])=>{
 let bad=0n;
 for(let v=1;v<=B;v++){
  let r=BigInt(v)*a%b;
  if(N*r<b||N*r>(N-1n)*b)bad|=1n<<BigInt(v-1);
 }
 return {bad,t:`${a}/${b}`};
});
const pop=x=>x.toString(2).replace(/0/g,"").length;
arr.sort((a,b)=>pop(a.bad)-pop(b.bad));
const minimal=[];
for(const x of arr)if(!minimal.some(y=>(x.bad&y.bad)===y.bad))minimal.push(x);
let calls=0;const memo=new Set();
function hit(mask,k){
 calls++;
 if(memo.has(mask))return false;
 const remaining=minimal.filter(x=>!(x.bad&mask));
 if(!remaining.length)return true;
 if(!k)return false;
 let b=remaining[0].bad;
 while(b){let bit=b&-b;b-=bit;if(hit(mask|bit,k-1))return true}
 memo.add(mask);return false;
}
const possible=hit(0n,K);
function choose(n,k){let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r}
console.log(JSON.stringify({max_speed:B,runners:Number(N),nonzero_speed_count:K,
 status:possible?"INCONCLUSIVE":"PASS",covered_cases:possible?null:choose(B,K).toString(),
 search_calls:calls,candidate_count:T.length,retained_witness_count:minimal.length,
 scope:"Finite bounded-speed family only"},null,2));
process.exitCode=possible?1:0;
