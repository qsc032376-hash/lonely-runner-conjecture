// Independent check of the prime-count tight-lift construction.
function find(u,p){
 for(let m=1;m<p;m++){
  const values=u.map((x,j)=>(x+m*(j+1))%p);
  if(values.includes(0))continue;
  const S=new Set(values);
  for(let s=1;s<p;s++){
   if(values.every(x=>(s*x)%p!==p-1))return [s,s*m%p];
  }
 }
 return null;
}
function check(x,p,Q){
 const u=x.map(v=>Number((v%BigInt(p)+BigInt(p))%BigInt(p)));
 let a,b;
 if(u.every(v=>v!==0)){a=1n;b=BigInt(p);}
 else {
  if(u.every(v=>v===0))return "ALL_ZERO";
  const pair=find(u,p);if(!pair)throw Error("finite-field lemma failed");
  const [s,n]=pair.map(BigInt),N=BigInt(p),D=BigInt(Q),r=(n*D+N-1n)/N;
  a=s*D+N*r;b=N*D;
 }
 if(!x.every(v=>{let z=(v*a%b+b)%b;return BigInt(p)*(z<b-z?z:b-z)>=b}))throw Error("invalid witness");
 return "PASS";
}
function demo(){
 let small=[];
 for(const p of [3,5,7]){
  let mixed=0;for(let a=0;a<p**(p-1);a++){
   let z=a,u=[];for(let i=1;i<p;i++){u.push(z%p);z=Math.floor(z/p);}
   if(u.includes(0)&&u.some(v=>v!==0)){if(!find(u,p))throw Error("small-field failure");mixed++;}
  }small.push({p,enumerated:p**(p-1),mixed});
 }
 let seed=773;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 const p=19,rows=[];for(const Q of [324,325,326,592,1000]){
  let pass=0,skipped=0;for(let j=0;j<200;j++){
   let x=Array.from({length:18},(_,i)=>BigInt(i+1)+BigInt(Q)*BigInt(rnd(20001)-10000));
   if(check(x,p,Q)==="PASS")pass++;else skipped++;
  }rows.push({p,Q,pass,skipped});
 }
 return {small,rows,scope:"Exact regression checks supplement algebraic proof; not a prime-gate replay"};
}

console.log(JSON.stringify(demo(),null,2));
