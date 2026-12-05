// Exact completeness checker for a list of inclusion-minimal covers.
// A list is complete iff no cover of size <= K avoids containing every listed cover.
function edges(q,K){const n=(q-1)/2;return Array.from({length:n},(_,i)=>{let b=0n;for(let r=1;r<=n;r++){let x=(i+1)*r%q;if((K+1)*Math.min(x,q-x)<q)b|=1n<<BigInt(r-1)}return b})}
function pop(x){let n=0;while(x){x&=x-1n;n++}return n}
function enumerate(E,K){const seen=new Set(),out=new Set();function dfs(S){if(seen.has(S))return;seen.add(S);let U=E.find(e=>!(e&S));if(U===undefined){if(E.reduce((p,e)=>{let t=e&S;return t&&!(t&(t-1n))?p|t:p},0n)===S)out.add(S);return;}if(pop(S)>=K)return;while(U){let b=U&-U;U-=b;dfs(S|b)}}dfs(0n);return [...out]}
function verify(E,K,L,budget=3000000){
 let uniq=new Set(L);if(uniq.size!==L.length)throw Error("duplicate");
 for(const c of L){if(c<=0n||pop(c)>K||E.some(e=>!(e&c)))throw Error("not cover");
 let p=0n;for(const e of E){const t=e&c;if(t&&!(t&(t-1n)))p|=t;}if(p!==c)throw Error("not minimal")}
 let nodes=0,knownPrunes=0,deadPrunes=0,missing=null,limited=false;
 function dfs(S,F,k){if(missing!==null||limited)return;if(++nodes>budget){limited=true;return;}
  // Known cover is a monotone obstruction to an unlisted minimal cover.
  if(L.some(c=>(c&S)===c)){knownPrunes++;return;}
  let branch=0n,min=Infinity;
  for(const e of E)if(!(e&S)){const z=e&~F;if(!z){deadPrunes++;return;}const n=pop(z);if(n<min){min=n;branch=z;}}
  if(!branch){missing=S;return;}if(k===K)return;
  while(branch){const b=branch&-branch;branch-=b;dfs(S|b,F,k+1);F|=b;}
 }
 dfs(0n,0n,0);
 return {status:limited?"UNKNOWN":missing!==null?"MISSING":"COMPLETE",nodes,knownPrunes,deadPrunes,missing:missing===null?null:missing.toString()};
}
function demo(){const rows=[];for(const q of [31,37,53]){
 const E=edges(q,18),L=enumerate(E,18),full=verify(E,18,L),mut=verify(E,18,L.slice(1));
 if(full.status!=="COMPLETE"||mut.status!=="MISSING"||BigInt(mut.missing)!==L[0])throw Error("audit mismatch");
 rows.push({q,list_size:L.length,full,removed_mask:L[0].toString(),mutated:mut});
 }return {rows,scope:"Completeness verification of independently generated small-q cover lists only, not upstream H5 or full prime gates"}}

console.log(JSON.stringify(demo(),null,2));
