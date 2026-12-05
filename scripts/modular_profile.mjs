// Exact modular hitting-set profiles for N=20.
// Run: node scripts/modular_profile.mjs 80
// Universe is nonzero residues modulo q, up to sign. Zero is excluded,
// so the conclusions are conditional on q dividing none of the speeds.
function profile(q, cap=300000) {
 const n=Math.floor(q/2), bits=Array.from({length:n},(_,i)=>1n<<BigInt(i));
 const pop=x=>x.toString(2).replace(/0/g,"").length;
 const raw=[];
 for(let a=1;a<=n;a++){
  let e=0n;
  for(let r=1;r<=n;r++){const x=(a*r)%q;if(20*Math.min(x,q-x)<q)e|=bits[r-1];}
  raw.push(e);
 }
 if(raw.includes(0n))return {q,status:"DIVISOR_FORCED",reason:"empty bad edge"};
 raw.sort((a,b)=>pop(a)-pop(b));
 const E=[];for(const e of raw)if(!E.some(f=>(e&f)===f))E.push(e);
 // Greedy upper bound, verified against every original edge.
 let upperMask=0n;
 while(E.some(e=>!(e&upperMask))){
  let best=0n, score=-1;
  for(const bit of bits){let s=E.filter(e=>!(e&upperMask)&&(e&bit)).length;if(s>score){score=s;best=bit}}
  upperMask|=best;
 }
 let upper=pop(upperMask),lower=0,nodes=0;
 function search(k){
  const memo=new Set();
  function go(s,r){
   if(++nodes>cap)return null;
   if(memo.has(s))return false;
   let pack=0n, count=0, branch=null;
   for(const e of E)if(!(e&s)){
    if(branch===null)branch=e;
    if(!(e&pack)){pack|=e;if(++count>r)return false;}
   }
   if(branch===null)return s;
   if(!r)return false;
   while(branch){const b=branch&-branch;branch-=b;const x=go(s|b,r-1);if(x!==false)return x;}
   memo.add(s);return false;
  }
  return go(0n,k);
 }
 // Packing at root is a valid starting lower bound.
 let used=0n;for(const e of E)if(!(e&used)){used|=e;lower++;}
 while(lower<upper){
  const x=search(lower);
  if(x===null)break;
  if(x===false){lower++;continue;}
  upper=pop(x);upperMask=x;break;
 }
 if(!raw.every(e=>Boolean(e&upperMask)))throw Error("invalid upper witness");
 return {q,status:lower===upper?"EXACT":"BOUNDED",lower,upper,nodes,edges:E.length,
  witness:bits.flatMap((b,i)=>upperMask&b?[i+1]:[])};
}
function run(max=80){if(!Number.isSafeInteger(max)||max<2||max>500)throw Error("max must be 2..500");return Array.from({length:max-1},(_,i)=>profile(i+2));}

const arg=process.argv[2]??"80";
if(arg==="--single"){const q=Number(process.argv[3]),cap=Number(process.argv[4]??300000);if(!Number.isSafeInteger(q)||q<2||q>500||!Number.isSafeInteger(cap)||cap<1)throw Error("invalid q or budget");console.log(JSON.stringify(profile(q,cap),null,2));}else console.log(JSON.stringify(run(Number(arg)),null,2));
