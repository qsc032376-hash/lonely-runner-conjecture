// Generic exact lift of folded multisets mod m to mod m*d. Reads parents (18 ints per line) from stdin.
// Closes leaves: uncovered numerator (prune), all-divisible-by-p (primitivity), tight (M>=324, gcd(M,19)=1).
// Reports per-parent counts; orbits reduced by units of M whose image stabilizes the parent (canonical lexmin).
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 u128;
int M,m,d,K=18; vector<int> A; vector<vector<u128>> W; int NW; vector<int> U,Ustab; vector<vector<int>> opt; vector<vector<u128>> suf;
long long nodes,leaves,divl,tightl; set<vector<int>> surv; vector<int> cur,tightCanon;
int fold(long long x,int mod){x%=mod;if(x<0)x+=mod;return (int)min<long long>(x,mod-x);}
vector<int> canonUnder(const vector<int>&s,const vector<int>&units){vector<int> b=s;for(int a:units){vector<int>t;for(int v:s)t.push_back(fold((long long)v*a,M));sort(t.begin(),t.end());b=min(b,t);}return b;}
bool full(const vector<u128>&c,int i){for(int w=0;w<NW;w++){u128 f=(w<NW-1||A.size()%128==0)?~(u128)0:(((u128)1<<(A.size()%128))-1); if((c[w]|suf[i][w])!=f)return false;}return true;}
void dfs(int i,vector<u128> cov){nodes++; if(!full(cov,i))return;
 if(i==K){leaves++; vector<int>s=cur; sort(s.begin(),s.end());
  for(int p=2;p<=M;p++){ if(M%p)continue; bool pr=true; for(int z=2;z*z<=p;z++) if(p%z==0) pr=false; if(!pr) continue; bool all=true; for(int v:s) if(v%p) all=false; if(all){divl++;return;} }
  if(M>=324&&M%19){ if(canonUnder(s,U)==tightCanon){tightl++;return;} }
  surv.insert(canonUnder(s,Ustab)); return;}
 for(int v:opt[i]){cur.push_back(v); auto c=cov; for(int w=0;w<NW;w++) c[w]|=W[v][w]; dfs(i+1,c); cur.pop_back();}}
int main(int argc,char**argv){ m=atoi(argv[1]); d=atoi(argv[2]); M=m*d;
 for(int a=1;a<=M/2;a++) if(a%d) A.push_back(a); NW=(A.size()+127)/128;
 W.assign(M/2+1,vector<u128>(NW,0)); for(int v=0;v<=M/2;v++) for(size_t k=0;k<A.size();k++) if(19LL*fold((long long)A[k]*v,M)<M) W[v][k/128]|=(u128)1<<(k%128);
 for(int a=1;a<=M/2;a++) if(__gcd(a,M)==1) U.push_back(a);
 {vector<int>t; for(int i=1;i<=K;i++) t.push_back(fold(i,M)); sort(t.begin(),t.end()); tightCanon=canonUnder(t,U);}
 string line; long long P=0,TN=0,TL=0,TD=0,TT=0,TS=0;
 while(getline(cin,line)){ istringstream is(line); vector<int> x(K); for(int&v:x) is>>v; if(!is) continue; P++;
  sort(x.begin(),x.end()); Ustab.clear(); for(int a:U){vector<int>t; for(int v:x) t.push_back(fold((long long)a*v,m)); sort(t.begin(),t.end()); if(t==x) Ustab.push_back(a);}
  opt.assign(K,{}); for(int i=0;i<K;i++){set<int>S; for(int j=0;j<d;j++) S.insert(fold(x[i]+(long long)m*j,M)); opt[i]=vector<int>(S.begin(),S.end());}
  // order runners by fewest coverage options? keep given order
  suf.assign(K+1,vector<u128>(NW,0)); for(int i=K-1;i>=0;i--){suf[i]=suf[i+1]; for(int v:opt[i]) for(int w=0;w<NW;w++) suf[i][w]|=W[v][w];}
  nodes=leaves=divl=tightl=0; surv.clear(); dfs(0,vector<u128>(NW,0));
  TN+=nodes;TL+=leaves;TD+=divl;TT+=tightl;TS+=surv.size();
  if(getenv("DUMP")) for(auto&s:surv){for(int v:s) printf("%d ",v); printf("\n");}
  fprintf(stderr,"parent %lld nodes %lld lifts %lld div %lld tight %lld surv_orbits %zu\n",P,nodes,leaves,divl,tightl,surv.size()); }
 fprintf(stderr,"TOTAL M=%d parents %lld nodes %lld lifts %lld div %lld tight %lld surv %lld\n",M,P,TN,TL,TD,TT,TS);}
