// Independent ledger deletion audit. No floating-point decisions.
function run(tsv){
 const qs=tsv.trim().split(/\r?\n/).slice(1).map(x=>BigInt(x.split("\t")[0]));
 if(qs.length!==102||new Set(qs).size!==102||qs.some((q,i)=>i&&q<=qs[i-1]))throw Error("unexpected ledger");
 let P=232792560n;for(const q of qs)P*=q;
 const den=100000000000n,lo=271828182845n,hi=271828182846n;
 let fact=1n,s=1n;for(let i=1n;i<=18n;i++){fact*=i;s=s*i+1n;}
 if(s*den<=lo*fact||(18n*s+1n)*den>=18n*fact*hi)throw Error("e bracket");
 const rows=[];
 for(const [num,d] of [[6093n,10n],[608n,1n]]){
  const lower=lo**num,upper=hi**num,scale=den**num,base=P**d*scale;
  const classify=lost=>{const x=lost**d;if(base>upper*x)return "CLOSES";if(base<lower*x)return "BELOW";return "UNDECIDED";};
  const singles=qs.filter(q=>classify(q)==="CLOSES");
  let pairs=[],unknown=0;for(let i=0;i<qs.length;i++)for(let j=i+1;j<qs.length;j++){const c=classify(qs[i]*qs[j]);if(c==="CLOSES")pairs.push([Number(qs[i]),Number(qs[j])]);if(c==="UNDECIDED")unknown++;}
  if(qs.some(q=>classify(q)==="UNDECIDED")||unknown)throw Error("unresolved comparison");
  const smallestTriple=classify(qs[0]*qs[1]*qs[2]);
  if(smallestTriple!=="BELOW")throw Error("need triple audit");
  rows.push({threshold:Number(num)/Number(d),single_deletions_closing:singles.map(Number),single_count:singles.length,pair_count:pairs.length,pairs,all_triples_or_more_below:true,checked_pairs:qs.length*(qs.length-1)/2});
 }
 return {rows,scope:"Conditional arithmetic only, not a proof of any prime gate or product ceiling"};
}

import {readFileSync} from "node:fs";
console.log(JSON.stringify(run(readFileSync(process.argv[2],"utf8")),null,2));
