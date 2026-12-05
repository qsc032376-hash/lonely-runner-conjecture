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
 const pool=new Set(valid);let orbits=0;
 const units=Array.from({length:74},(_,i)=>i).filter(a=>a%2===1&&a%37!==0);
 while(pool.size){let v=pool.values().next().value;orbits++;
  for(const a of units){let dest=0;for(let i=0;i<18;i++){let r=(v&(1<<i))?37-(i+1):i+1;let x=a*r%74;x=Math.min(x,74-x);let j=Math.min(x,37-x)-1;if(x>18)dest|=1<<j;}if(!valid.includes(dest))throw Error("orbit closure");pool.delete(dest);}
 }
 return {D:String(D),prime_count:actual.length,routes,statuses,exact_e_upper_bound:true,exact_product_gt_e610:true,log_total_approx:total,margin_approx:total-609.3,product:String(P),q37_dyadic:{words:valid.length,orbits,enumerated:all+1}};
}
// Pass original pinned upstream TSV path as argument.
import { readFileSync } from "node:fs";
console.log(JSON.stringify(audit(readFileSync(process.argv[2],"utf8")),null,2));
