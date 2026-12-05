function census(q,K=18,cap=20000000){
const n=(q-1)/2,full=(1n<<BigInt(n))-1n,bit=i=>1n<<BigInt(i),pop=x=>x.toString(2).replace(/0/g,"").length;
const fold=x=>{x=x%q;return Math.min(x,q-x)};
const edges=Array.from({length:n},(_,a)=>{let b=0n;for(let r=1;r<=n;r++)if((K+1)*fold((a+1)*r)<q)b|=bit(r-1);return b});
const anchored=new Set();let nodes=0,stopped=false;
function dfs(S,F,k){if(stopped)return;if(++nodes>cap){stopped=true;return;}
let priv=0n,branch=0n,sz=Infinity;
for(const E of edges){let I=E&S;if(!I){let choices=E&~F;if(!choices)return;let z=pop(choices);if(z<sz){branch=choices;sz=z;}}else if(!(I&(I-1n)))priv|=I;}
if(priv!==S)return;
if(!branch){anchored.add(S);return;}if(k===K)return;
while(branch){let b=branch&-branch;branch-=b;dfs(S|b,F,k+1);F|=b;}
}
dfs(1n,0n,1);
const hist={},orbits={},anchoredHist={},visited=new Set();let rootMultisetsRawUpper=0n;
function C(n,k){let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;}
for(const S of anchored){let k=pop(S);anchoredHist[k]=(anchoredHist[k]??0)+1;if(visited.has(S))continue;let orbit=new Set();
for(let a=1;a<=n;a++){let T=0n;for(let r=1;r<=n;r++)if(S&bit(r-1))T|=bit(fold(a*r)-1);orbit.add(T);if(T&1n){if(!anchored.has(T)&&!stopped)throw Error("anchor orbit closure");visited.add(T);}}
hist[k]=(hist[k]??0)+orbit.size;orbits[k]=(orbits[k]??0)+1;rootMultisetsRawUpper+=BigInt(orbit.size)*C(n+K-k-1,K-k);
}
return {q,n,status:stopped?"PARTIAL":"COMPLETE",nodes,anchored_covers:anchored.size,anchoredHist,minimal_covers:Object.values(hist).reduce((a,b)=>a+b,0),hist,orbits,root_multiset_raw_upper:String(rootMultisetsRawUpper)};
}

console.log(JSON.stringify([31,37,53,71,73].map(q=>census(q)),null,2));
