function audit(tsv){
 const lines=tsv.trim().split(/\r?\n/), rows=lines.slice(1).map(x=>x.split("\t"));
 const prime=n=>n>=2&&Array.from({length:Math.max(0,Math.floor(Math.sqrt(n))-1)},(_,i)=>i+2).every(d=>n%d!==0);
 const expected=[31,37,53,71,73,...Array.from({length:607},(_,i)=>127+i).filter(n=>prime(n)&&![139,229,233].includes(n))];
 const actual=rows.map(r=>Number(r[0]));if(JSON.stringify(actual)!==JSON.stringify(expected)||actual.length!==102)throw Error("prime list");
 let D=1n;function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 for(let i=1n;i<=19n;i++)D=D/gcd(D,i)*i;
 let P=D,routes={},statuses={};
 for(const [q,log,route,status,sha] of rows){if(gcd(D,BigInt(q))!==1n||!["CERTIFIED","CERTIFIED-BYHAND"].includes(status)||!(route==="tree-pure"?sha==="pure-tree-gathered":/^[a-f0-9]{64}$/.test(sha)))throw Error("metadata");P*=BigInt(q);routes[route]=(routes[route]??0)+1;statuses[status]=(statuses[status]??0)+1;}
 // e < A/B by Taylor expansion with rigorous rational tail.
 const A=13591409143n,B=5000000000n;let f=1n,s=1n;for(let i=1n;i<=16n;i++){f*=i;s=s*i+1n;}
 // sum through 16 plus tail <= (1/16!)/16, by geometric comparison
 if((16n*s+1n)*B>=16n*f*A)throw Error("e upper bound");
 if(A**610n>=P*B**610n)throw Error("integer inequality");
 const total=Math.log(Number(D))+actual.reduce((a,q)=>a+Math.log(q),0);
 const q=37,m=74,N=19,valid=[];
 const constraints=[];
 for(let a=1;a<=37;a++){
  let z=0,o=0;for(let i=0;i<18;i++){let r=i+1;let x=(a*r)%m,y=(a*(37-r))%m;if(N*Math.min(x,m-x)<m)z|=1<<i;if(N*Math.min(y,m-y)<m)o|=1<<i;}
  constraints.push([z,o]);
 }
 const all=(1<<18)-1;
 for(let mask=0;mask<=all;mask++){if(constraints.every(([z,o])=>((z&~mask)|(o&mask))!==0))valid.push(mask);}
 const validSet=new Set(valid);const allEven=Array.from({length:18},(_,i)=>i).reduce((s,i)=>s|((i+1)%2?1<<i:0),0);
 if(!validSet.has(allEven))throw Error('missing all-even configuration');
 const pool=new Set(valid);let orbits=0;
 const units=Array.from({length:74},(_,i)=>i).filter(a=>a%2===1&&a%37!==0);
 while(pool.size){let v=pool.values().next().value;orbits++;
  for(const a of units){let dest=0;for(let i=0;i<18;i++){let r=(v&(1<<i))?37-(i+1):i+1;let x=a*r%74;x=Math.min(x,74-x);let j=Math.min(x,37-x)-1;if(x>18)dest|=1<<j;}if(!validSet.has(dest))throw Error("orbit closure");pool.delete(dest);}
 }
 const traces=[1,2,3,6,9,18].map(d=>{let count=0;for(let w=0;w<1<<d;w++){const bit=i=>(w>>(i%d))&1;let ok=true;for(let i=0;i<d;i++)if(bit(i)&&bit(i+4)&&!bit(i+5)){ok=false;break;}if(ok)count++;}return count;});
 if(valid.length!==16156||orbits!==906||JSON.stringify(traces)!==JSON.stringify([2,2,5,29,77,16157]))throw Error('q37 census mismatch');
 return {D:String(D),prime_count:actual.length,routes,statuses,exact_e_upper_bound:true,exact_product_gt_e610:true,log_total_approx:total,margin_approx:total-609.3,product:String(P),q37_dyadic:{words:valid.length,orbits_including_all_even:orbits,primitive_words:valid.length-1,primitive_orbits:orbits-1,cyclic_word_traces:traces,enumerated:all+1}};
}
// Pass original pinned upstream TSV path as argument.
import { readFileSync } from "node:fs";
console.log(JSON.stringify(audit(readFileSync(process.argv[2],"utf8")),null,2));
