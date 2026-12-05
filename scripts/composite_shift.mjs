// Check constructive composite-shift lemma on deterministic instances.
// No floating-point arithmetic in witness verification.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function good(v,a,b){let r=BigInt(v)*a%b;return 20n*(r<b-r?r:b-r)>=b}
function lift(V,d,a,b){
 const W=V.filter(v=>v%d===0),E=V.filter(v=>v%d!==0);
 if(!W.every(v=>good(v,a,b)))return {status:"NO_BASE"};
 const cost=E.reduce((s,v)=>{let g=gcd(v,d);return s+g*Math.floor((d/g+9)/10)},0);
 if(cost>=d)return {status:"NOT_CERTIFIED",cost};
 for(let j=0;j<d;j++){const x=a*BigInt(d)+BigInt(j)*b,y=b*BigInt(d);
 if(V.every(v=>good(v,x,y)))return {status:"PASS",cost};}
 throw Error("lemma violated");
}
let seed=123456789;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const rows=[];for(let d=2;d<=100;d++){
 let pass=0,skip=0;
 for(let i=0;i<200;i++){
 // 19 distinct speeds, divisible group has base witness 1/(20*d).
 let V=new Set();let e=1+rand(9);
 while(V.size<19-e)V.add(d*(1+rand(19)));
 while(V.size<19){let v=1+rand(10000);if(v%d)V.add(v)}
 const r=lift([...V],d,1n,20n*BigInt(d));if(r.status==="PASS")pass++;else skip++;
 }
 rows.push({d,pass,skip});
}
console.log(JSON.stringify({scope:"deterministic tests of sufficient condition, not exhaustive LRC",rows,total_pass:rows.reduce((s,x)=>s+x.pass,0),total_skip:rows.reduce((s,x)=>s+x.skip,0)},null,2));
