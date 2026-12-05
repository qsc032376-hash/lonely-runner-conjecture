// Exact prefix census, streaming over parent orbits, with local stabilizer symmetry.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const fold=(x,m)=>{x%=m;return Math.min(x,m-x)};
const key=x=>x.join(",");
const units=m=>Array.from({length:Math.floor(m/2)},(_,i)=>i+1).filter(a=>gcd(a,m)===1);
function image(x,a,m){return x.map(v=>fold(v*a,m)).sort((a,b)=>a-b)}
function audit(q,maxDepth,budget){
 const n=(q-1)/2,base=Array.from({length:n},(_,i)=>i+1),seen=new Set(),roots=[];
 let rawRoots=0;
 function extra(s,lo,k){if(!k){rawRoots++;let x=[...base,...s].sort((a,b)=>a-b);if(!seen.has(key(x))){roots.push(x);for(const a of units(q))seen.add(key(image(x,a,q)));}return;}for(let a=lo;a<=n;a++)extra([...s,a],a,k-1);}
 extra([],1,18-n);
 let parents=roots,levels=[];
 for(let depth=1;depth<=maxDepth;depth++){
  const m=q*2**(depth-1),M=2*m,U=units(M),odd=Array.from({length:Math.ceil(m/2)},(_,i)=>2*i+1).filter(a=>a<=m),full=(1n<<BigInt(odd.length))-1n;
  const masks=Array.from({length:m+1},(_,v)=>odd.reduce((s,a,i)=>19*fold(a*v,M)<M?s|(1n<<BigInt(i)):s,0n));
  let nodes=0,visitedParents=0,leaves=0,div=0,closed=0,tight=0,surviving=0,stopped=false;
  const next=[],examples=[],tightKeys=new Set();
  if(M>=325)for(const a of U)tightKeys.add(key(image(Array.from({length:18},(_,i)=>i+1),a,M)));
  for(const parent of parents){
   const pkey=key(parent);
   // A unit of the child modulus relates two lifts of this parent iff its reduction stabilizes the parent.
   const stab=U.filter(a=>key(image(parent,a,m))===pkey);
   const groups=[];for(const v of parent){const g=groups[groups.length-1];if(g&&g.v===v)g.k++;else groups.push({v,k:1});}
   const choices=groups.map(({v,k})=>Array.from({length:k+1},(_,j)=>({j,mask:(j<k?masks[v]:0n)|(j?masks[m-v]:0n)})));
   const suffix=Array(groups.length+1).fill(0n);for(let i=groups.length-1;i>=0;i--)suffix[i]=suffix[i+1]|choices[i].reduce((s,c)=>s|c.mask,0n);
   const x=[];
   function dfs(i,covered){if(stopped)return;if(++nodes>budget){stopped=true;return;}if((covered|suffix[i])!==full)return;
    if(i===groups.length){
     leaves++;
     if(x.every(v=>v%2===0)){div++;return;}
     for(let d=2;d<=2**depth;d*=2){let cost=0,e=0;for(const v of x)if(v%d){const g=gcd(v,d);cost+=g*Math.ceil(2*d/(19*g));e++;}if(e&&cost<d){closed++;return;}}
     const sorted=x.slice().sort((a,b)=>a-b),k=key(sorted);
     if(tightKeys.has(k)){tight++;return;}
     // Numeric order isn't required: lexicographic string order is a total order.
     if(stab.some(a=>a!==1&&key(image(sorted,a,M))<k))return;
     surviving++;
     if(examples.length<3)examples.push(sorted);
     if(depth<maxDepth)next.push(sorted);
     return;
    }
    const {v,k}=groups[i];for(const {j,mask} of choices[i]){for(let z=0;z<k-j;z++)x.push(v);for(let z=0;z<j;z++)x.push(m-v);dfs(i+1,covered|mask);x.length-=k;if(stopped)return;}
   }
   dfs(0,0n);if(stopped)break;visitedParents++;
  }
  levels.push({depth,modulus:M,status:stopped?"PARTIAL":"COMPLETE",input_orbits:parents.length,visitedParents,nodes,blocking_lifts_from_reps:leaves,div,closed,tight,surviving_orbits:surviving,examples});
  if(stopped||!surviving)break;parents=next;
 }
 return {q,rawRoots,initial_orbits:roots.length,levels};
}
const run=()=>[audit(31,1,5000000),audit(37,2,30000000)];

console.log(JSON.stringify(run(),null,2));
