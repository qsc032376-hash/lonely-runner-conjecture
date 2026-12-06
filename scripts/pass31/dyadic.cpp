#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;using ll=long long;
int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int tz(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
struct H{size_t operator()(U x)const{uint64_t a=x,b=x>>64;return a^(b*0x9e3779b97f4a7c15ULL);}};
int p,M,K,h,cap,sz;ll nodes;vector<U> masks,adj[128],parts;vector<int> maxima,us,witness;unordered_set<U,H> memo[13];
bool feasible(U left,int r){if(pc(left)>r*sz)return false;for(int i=0;i<(int)parts.size();i++)if(pc(left&parts[i])>r*maxima[i])return false;return true;}
bool rec(U left,int r){if(++nodes>cap)throw 1;if(!left)return true;if(!r||!feasible(left,r))return false;if(memo[r].count(left))return false;
 vector<U> opts;int best=1000;U t=left;
 while(t){int j=tz(t);t&=t-1;vector<U> now;for(U a:adj[j]){U m=a&left;if(feasible(left&~m,r-1))now.push_back(m);}if(now.empty()){memo[r].insert(left);return false;}if((int)now.size()<best){best=now.size();opts=move(now);if(best==1)break;}}
 sort(opts.begin(),opts.end(),[](U a,U b){int x=pc(a),y=pc(b);return x==y?a<b:x>y;});opts.erase(unique(opts.begin(),opts.end()),opts.end());
 for(U m:opts)if(rec(left&~m,r-1)){for(int i=0;i<(int)masks.size();i++)if((masks[i]&left)==m){witness.push_back(us[i]);break;}return true;}memo[r].insert(left);return false;
}
int main(int argc,char**argv){p=atoi(argv[1]);M=atoi(argv[2]);K=atoi(argv[3]);cap=atoi(argv[4]);h=M/2;assert(h<128&&M%p==0&&(M/p==2||M/p==4||M/p==8));map<int,U> classes;for(int a=1;a<=h;a++)classes[gcd(a,M)]|=U(1)<<(a-1);for(auto [g,m]:classes)parts.push_back(m);maxima.resize(parts.size());for(int u=1;u<=h;u++)if(u%p){U m=0;for(int a=1;a<=h;a++){int x=a*u%M;if(min(x,M-x)<=K)m|=U(1)<<(a-1);}us.push_back(u);masks.push_back(m);sz=max(sz,pc(m));for(int i=0;i<(int)parts.size();i++)maxima[i]=max(maxima[i],pc(m&parts[i]));for(int j=0;j<h;j++)if((m>>j)&1)adj[j].push_back(m);}assert(us[0]==1);U full=(U(1)<<h)-1;try{bool sat=rec(full&~masks[0],11);if(sat){witness.push_back(1);U m=0;for(int i:witness)m|=masks[find(us.begin(),us.end(),i)-us.begin()];assert(m==full&&witness.size()<=12);}cout<<p<<" "<<M<<" "<<K<<" "<<(sat?"SAT":"UNSAT")<<" "<<nodes;for(int i:witness)cout<<" "<<i;cout<<"\n";}catch(int){cout<<p<<" "<<M<<" "<<K<<" UNKNOWN "<<nodes<<"\n";}}
