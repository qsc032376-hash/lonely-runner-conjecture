// Independent PDD exponent audit. Inputs are nonnegative integers.
function e(b,k){return Math.floor((b+k-1)/k)}
function run(ledger,accel){
 let checked=0;for(let b=0;b<=256;b++)for(let k=1;k<=18;k++){
   let m=Infinity;for(let a=0;a<=b;a++)m=Math.min(m,Math.max(k*a,b)-(k-1)*a);
   if(m!==e(b,k))throw Error("closed form mismatch");checked++;
 }
 // D18=2^4*3^2*5*7*11*13*17*19
 const factors=[[2,4],[3,2],[5,1],[7,1],[11,1],[13,1],[17,1],[19,1]];
 const residual=Array.from({length:18},(_,i)=>({k:i+1,D_residual:String(factors.reduce((s,[p,b])=>s*BigInt(p)**BigInt(e(b,i+1)),1n))}));
 const L=new Map(ledger.trim().split(/\r?\n/).slice(1).map(x=>{const a=x.split("\t");return [a[0],a]}));
 let rowsK=0n,rowsKm1=0n;const rows=accel.trim().split(/\r?\n/).slice(1).map(x=>{
   const [q,sha,r,s,method,status]=x.split("\t"),v=L.get(q);
   if(!v||v[4]!==sha||v[2]!=="gate-block-accel"||status!=="PASS"||!/^[a-f0-9]{64}$/.test(sha))throw Error("metadata mismatch");
   rowsK+=BigInt(r);rowsKm1+=BigInt(s);
   return {q:Number(q),hash_strings_match:true,rowsK:r,rowsKm1:s,method,reported_status:status};
 });
 if(rows.length!==6||new Set(rows.map(r=>r.q)).size!==6||[...L.values()].filter(v=>v[2]==="gate-block-accel").length!==6)throw Error("route count");
 return {checked_exponent_pairs:checked,residual,accelerated_metadata:{rows,rowsK:String(rowsK),rowsKm1:String(rowsKm1),total_rows:String(rowsK+rowsKm1)},scope:"Independent exponent arithmetic and metadata consistency only; no certificate bytes checked"};
}

import {readFileSync} from "node:fs";
console.log(JSON.stringify(run(readFileSync(process.argv[2],"utf8"),readFileSync(process.argv[3],"utf8")),null,2));
