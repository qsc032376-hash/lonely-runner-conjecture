#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;using ll=long long;
int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int tz(U x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
struct H{size_t operator()(U x)const{return (uint64_t)x^((uint64_t)(x>>64)*0x9e3779b97f4a7c15ULL);}};
int d,K,h,cap,nb;ll nodes;vector<int> req,us;vector<U> masks,parts;vector<int> adj[128];vector<array<int,2>> maxima;unordered_set<U,H> memo[13][11];
bool feasible(U left,int r,int e){for(int i=0;i<(int)parts.size();i++){auto a=maxima[i];if(pc(left&parts[i])>r*a[1]+min(r,e)*max(0,a[0]-a[1]))return false;}return true;}
bool rec(U left,int r,int e){if(++nodes>cap)throw 1;if(!left)return true;if(!r||!feasible(left,r,e))return false;e=min(e,r);if(memo[r][e].count(left))return false;
 vector<pair<U,int>> opts;int best=10000;U t=left;
 while(t){int j=tz(t);t&=t-1;vector<pair<U,int>> now;for(int i:adj[j]){int ev=!(us[i]%2)&&d%2==0;if(ev>e)continue;U m=masks[i]&left;if(feasible(left&~m,r-1,e-ev))now.emplace_back(m,ev);}if(now.empty()){memo[r][e].insert(left);return false;}if((int)now.size()<best){best=now.size();opts=move(now);if(best==1)break;}}
 sort(opts.begin(),opts.end(),[](auto a,auto b){int x=pc(a.first),y=pc(b.first);return x==y?a<b:x>y;});opts.erase(unique(opts.begin(),opts.end()),opts.end());
 for(auto [m,ev]:opts)if(rec(left&~m,r-1,e-ev))return true;memo[r][e].insert(left);return false;
}
int main(int argc,char**argv){d=atoi(argv[1]);K=atoi(argv[2]);cap=atoi(argv[3]);h=d/2;for(int i=4;i<argc;i++)req.push_back(atoi(argv[i]));nb=h+req.size();assert(nb<128&&!req.empty());map<int,U> classes;for(int a=1;a<=h;a++)classes[gcd(a,d)]|=U(1)<<(a-1);parts.push_back((U(1)<<h)-1);for(auto [g,m]:classes)parts.push_back(m);for(int i=h;i<nb;i++)parts.push_back(U(1)<<i);maxima.resize(parts.size());for(int u=1;u<=h;u++){U m=0;for(int a=1;a<=h;a++){int x=a*u%d;if(min(x,d-x)<=K)m|=U(1)<<(a-1);}for(int j=0;j<(int)req.size();j++)if(u%req[j]==0)m|=U(1)<<(h+j);int idx=us.size();us.push_back(u);masks.push_back(m);for(int i=0;i<(int)parts.size();i++)maxima[i][d%2?1:u%2]=max(maxima[i][d%2?1:u%2],pc(m&parts[i]));for(int j=0;j<nb;j++)if((m>>j)&1)adj[j].push_back(idx);}U full=(U(1)<<nb)-1;try{bool sat=false;int f=req.back();for(int g=f;g<d;g+=f)if(d%g==0){int ev=d%2==0&&g%2==0;assert(g<=h);if(rec(full&~masks[g-1],11,10-ev)){sat=true;break;}}cout<<d<<" "<<K<<" "<<(sat?"SAT":"UNSAT")<<" "<<nodes<<"\n";}catch(int){cout<<d<<" "<<K<<" UNKNOWN "<<nodes<<"\n";}}
