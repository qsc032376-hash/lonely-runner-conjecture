#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;using ll=long long;
int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int tz(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
struct H{size_t operator()(U x)const{uint64_t a=x,b=x>>64;return a^(b*0x9e3779b97f4a7c15ULL);}};
int p,K,h;ll nodes,cap;vector<U> masks,adj[128];unordered_set<U,H> memo[13];vector<int> witness;
bool rec(U left,int r){if(++nodes>cap)throw 1;if(!left)return true;int cnt=pc(left);if(!r||cnt>r*K)return false; if(memo[r].count(left))return false;
 int need=cnt-(r-1)*K;vector<U> opts;int best=1000;U t=left;
 while(t){int j=tz(t);t&=t-1;vector<U> now;for(U a:adj[j]){U m=a&left;if(pc(m)>=need)now.push_back(m);}if(now.empty()){memo[r].insert(left);return false;}if((int)now.size()<best){best=now.size();opts=move(now);if(best==1)break;}}
 if(cnt>r*(K-1)){int full=0;for(U m:masks)if((m&left)==m)++full;if(full<cnt-r*(K-1)){memo[r].insert(left);return false;}}
 sort(opts.begin(),opts.end(),[](U a,U b){int x=pc(a),y=pc(b);return x==y?a<b:x>y;});opts.erase(unique(opts.begin(),opts.end()),opts.end());
 for(U m:opts)if(rec(left&~m,r-1)){for(int i=0;i<h;i++)if((masks[i]&left)==m){witness.push_back(i+1);break;}return true;}
 memo[r].insert(left);return false;
}
int main(int argc,char**argv){p=atoi(argv[1]);K=atoi(argv[2]);cap=atoll(argv[3]);h=(p-1)/2;assert(h<128); if(K==0||12*K<h){cout<<p<<" "<<K<<" UNSAT 0\n";return 0;}for(int u=1;u<=h;u++){U m=0;for(int a=1;a<=h;a++){int x=a*u%p;if(min(x,p-x)<=K)m|=U(1)<<(a-1);}assert(pc(m)==K);masks.push_back(m);for(int j=0;j<h;j++)if((m>>j)&1)adj[j].push_back(m);}U full=(U(1)<<h)-1;try{bool sat=rec(full&~masks[0],11);if(sat){witness.push_back(1);U m=0;for(int i:witness)m|=masks[i-1];assert(m==full&&witness.size()<=12);}cout<<p<<" "<<K<<" "<<(sat?"SAT":"UNSAT")<<" "<<nodes;for(int i:witness)cout<<" "<<i;cout<<"\n";}catch(int){cout<<p<<" "<<K<<" UNKNOWN "<<nodes<<"\n";}}
