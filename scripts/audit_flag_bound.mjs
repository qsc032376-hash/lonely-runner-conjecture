// Conditional Allikvere flag bound, with exact rational shape certificate.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function f(a,b){let g=gcd(a<0n?-a:a,b);return [a/g,b/g]}
function mul(x,y){return f(x[0]*y[0],x[1]*y[1])}
function sub(x,y){return f(x[0]*y[1]-y[0]*x[1],x[1]*y[1])}
function gt(x,y){return x[0]*y[1]>x[1]*y[0]}
function logBig(x){const s=x.toString();return Math.log(Number(s.slice(0,15)))+(s.length-Math.min(15,s.length))*Math.log(10)}
function run(n){
 const N=BigInt(n),D=10000n;
 // a(u)=q(u)/u^(2/n) > 3/2.
 // On [i/D,(i+1)/D], q(u) >= q(i/D) and u <= (i+1)/D.
 for(let i=0n;i<D;i++){
  const q=D*D+2n*i*D-i*i;
  if((2n*q)**N *D**2n<= (3n*D*D)**N*(i+1n)**2n)throw Error("shape interval fails "+i);
 }
 let K=[1n,1n],prev=[0n,1n],last=null,minRatio=Infinity;
 for(let r=1n;r<N;r++){
  const B=f(4n*r*r,((N+1n)*(N+1n-r))**2n),c=sub(B,prev);
  if(last){if(!gt(mul(c,[3n,1n]),mul(last,[4n,1n])))throw Error("ratio fails");minRatio=Math.min(minRatio,Math.exp(logBig(c[0])+logBig(last[1])-logBig(c[1])-logBig(last[0])));}
  K=mul(K,c);prev=B;last=c;
 }
 // P^2 < K^(-n)*(2/3)^(n(n-1)), since H >= min(a)^(n-1).
 const pow=N*(N-1n),u=K[1]**N*2n**pow,v=K[0]**N*3n**pow;
 const approx=(logBig(u)-logBig(v))/2;
 // e > 271828/100000: sum 1/j! for j<=10.
 let fact=1n,sum=1n;for(let j=1n;j<=10n;j++){fact*=j;sum=sum*j+1n;}
 const A=271828n,B=100000n;if(sum*B<=fact*A)throw Error("e lower bound");
 let ceiling=BigInt(Math.ceil(approx));
 while(u*B**(2n*ceiling)>=v*A**(2n*ceiling))ceiling++;
 return {n,total_runners:n+1,shape_intervals:Number(D),ratio_min_approx:minRatio,K_num:String(K[0]),K_den:String(K[1]),log_product_ceiling_approx:approx,strict_integer_log_ceiling:Number(ceiling)};
}

console.log(JSON.stringify([18,19].map(run),null,2));
