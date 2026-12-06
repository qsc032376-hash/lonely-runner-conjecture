// q=37 adaptive lift: root {1..18} mod 37 -> mod 37*d. Exact enumeration of all d^18 lifts with
// coverage pruning; counts surviving lifts and unit orbits. Integer arithmetic only.
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 u128;
int M,m,d; vector<int> A; vector<u128> mask; vector<vector<int>> opt; vector<u128> suf; u128 FULL;
long long nodes=0,leaves=0,divleaf=0; set<vector<int>> orbits; vector<int> cur; vector<int> U;
int fold(long long x,int mod){x%=mod;if(x<0)x+=mod;return min<long long>(x,mod-x);}
void dfs(int i,u128 cov){ nodes++; if((cov|suf[i])!=FULL) return;
 if(i==18){ leaves++; bool all=true; for(int v:cur) if(v%d) all=false; if(all&&d>1){divleaf++;return;}
   vector<int> s=cur; sort(s.begin(),s.end()); vector<int> best=s;
   for(int a:U){vector<int> t; for(int v:s) t.push_back(fold((long long)v*a,M)); sort(t.begin(),t.end()); best=min(best,t);} orbits.insert(best); return;}
 for(int v:opt[i]){cur.push_back(v); dfs(i+1,cov|mask[v]); cur.pop_back();}}
int main(int argc,char**argv){ m=37; d=atoi(argv[1]); M=m*d;
 // required numerators: a in 1..M/2 with (a*M/m... ) not reducible to level m, i.e. d does not divide a
 for(int a=1;a<=M/2;a++) if(a%d) A.push_back(a);
 if(A.size()>128){puts("too many");return 1;} FULL=0; for(size_t k=0;k<A.size();k++) FULL|=(u128)1<<k;
 mask.assign(M/2+1,0); for(int v=0;v<=M/2;v++) for(size_t k=0;k<A.size();k++) if(19*fold((long long)A[k]*v,M)<M) mask[v]|=(u128)1<<k;
 opt.resize(18); for(int c=1;c<=18;c++){set<int> S; for(int j=0;j<d;j++) S.insert(fold(c+37*j,M)); opt[c-1]=vector<int>(S.begin(),S.end());}
 // branch order: most constraining first (smallest union of option masks is irrelevant); keep natural
 suf.assign(19,0); for(int i=17;i>=0;i--){u128 u=0; for(int v:opt[i]) u|=mask[v]; suf[i]=suf[i+1]|u;}
 for(int a=1;a<=M/2;a++) if(__gcd(a,M)==1) U.push_back(a);
 dfs(0,0); printf("{\"d\":%d,\"M\":%d,\"numerators\":%zu,\"nodes\":%lld,\"surviving_lifts\":%lld,\"div_leaves\":%lld,\"orbits\":%zu}\n",d,M,A.size(),nodes,leaves,divleaf,orbits.size());}
