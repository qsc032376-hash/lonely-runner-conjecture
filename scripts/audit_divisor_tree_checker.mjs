// Small-instance independent divisor-tree checker. No K18 gate claim.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function prime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
function fold(x,m){x%=m;return Math.min(x,m-x)}
function canon(x,m){let best=null;for(let a=1;a<=m/2;a++)if(gcd(a,m)===1){const s=x.map(v=>fold(v*a,m)).sort((a,b)=>a-b).join(",");if(best===null||s<best)best=s;}return best}
function witness(x,m,N){for(let a=1;a<=m/2;a++)if(x.every(v=>N*fold(a*v,m)>=m))return a;return 0}
function validLeaf(x,m,q,K,t){
 if(t.type==="tight")return prime(K+1)&&m>=K*K&&gcd(m,K+1)===1&&canon(x,m)===canon(Array.from({length:K},(_,i)=>i+1),m);
 const d=t.d;if(!Number.isInteger(d)||d<2||(m/q)%d)return false;
 if(t.type==="div")return x.every(v=>v%d===0);
 if(t.type==="shift"){let sum=0,e=0;for(const v of x)if(v%d){const g=gcd(v,d);sum+=g*Math.floor((2*d+(K+1)*g-1)/((K+1)*g));e++;}return e>0&&sum<d;}
 return false;
}
function leaf(x,m,q,K){for(let d=2;d<=m/q;d++)for(const type of ["div","shift"]){const t={type,d};if(validLeaf(x,m,q,K,t))return t;}const t={type:"tight"};return validLeaf(x,m,q,K,t)?t:null;}
function roots(q,K){const out=new Set();function rec(x,lo){if(x.length===K){if(!witness(x,q,K+1))out.add(canon(x,q));return;}for(let r=lo;r<=q/2;r++)rec([...x,r],r);}rec([],1);return [...out].sort()}
function children(x,m,d,K){const M=m*d,out=new Set();function rec(i,y){if(i===x.length){if(!witness(y,M,K+1))out.add(canon(y,M));return;}for(let j=0;j<d;j++)rec(i+1,[...y,fold(x[i]+j*m,M)]);}rec(0,[]);return [...out].sort()}
const parse=s=>s.split(",").map(Number);
function build(q,K,depth,steps){function node(s,m,h){const x=parse(s),l=leaf(x,m,q,K);if(l)return l;if(h===depth)return {type:"open"};const d=steps[h],out={};for(const c of children(x,m,d,K))out[c]=node(c,m*d,h+1);return {type:"step",d,children:out};}const out={};for(const s of roots(q,K))out[s]=node(s,q,0);return {q,K,roots:out}}
function verify(cert){const {q,K}=cert;if(!Number.isInteger(K)||K<1||K>6||!prime(q)||q<=K+1||q>19)throw Error("small-checker range");let count=0,open=0,leaves=0;
 function keysEqual(expected,actual){if(!actual||JSON.stringify(expected)!==JSON.stringify(Object.keys(actual).sort()))throw Error("coverage mismatch");}
 function check(s,m,t,depth){if(++count>200000||depth>8||m>10000)throw Error("checker resource limit");const x=parse(s);
 if(t.type==="open"){open++;return;}if(t.type==="step"){if(!Number.isInteger(t.d)||t.d<2||t.d>5||m*t.d>10000||gcd(t.d,q)!==1)throw Error("bad step");const E=children(x,m,t.d,K);keysEqual(E,t.children);for(const c of E)check(c,m*t.d,t.children[c],depth+1);return;}
 if(!validLeaf(x,m,q,K,t))throw Error("false leaf");leaves++;}
 const R=roots(q,K);keysEqual(R,cert.roots);for(const s of R)check(s,q,cert.roots[s],0);return {status:open?"INCOMPLETE":"COMPLETE_CONDITIONAL",nodes:count,open,leaves,roots:R.length};}
function demo(){let rows=[],example,r;
 for(const [K,q] of [[2,5],[2,7],[4,7],[4,11],[4,13],[6,11]]){
 const cert=build(q,K,3,[2,2,2]);rows.push({K,q,...verify(cert)});if(!example){const s=Object.keys(cert.roots).find(s=>cert.roots[s].type==="step"&&Object.keys(cert.roots[s].children).length);if(s){example=cert;r=s;}}}
 if(!example)throw Error("no usable fixture");
 const failures={};function reject(name,mut){let c=JSON.parse(JSON.stringify(example));mut(c);try{verify(c);failures[name]=false;}catch(e){failures[name]=true;}}
 reject("omitted_root",c=>delete c.roots[r]);reject("false_div",c=>c.roots[r]={type:"div",d:2});reject("omitted_child",c=>delete c.roots[r].children[Object.keys(c.roots[r].children)[0]]);reject("false_tight",c=>c.roots[r]={type:"tight"});reject("false_shift",c=>c.roots[r]={type:"shift",d:2});reject("illegal_step",c=>c.roots[r].d=1);
 if(Object.values(failures).some(x=>!x))throw Error("bad certificate accepted");
 const incomplete=JSON.parse(JSON.stringify(example));incomplete.roots[r]={type:"open"};if(verify(incomplete).status!=="INCOMPLETE")throw Error("open branch accepted");
 return {rows,failures,open_branch_status:"INCOMPLETE",mutation_fixture:{K:example.K,q:example.q,root:r},scope:"Small K checker regression; not K18 gate certification"};}

console.log(JSON.stringify(demo(),null,2));
