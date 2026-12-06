#include <bits/stdc++.h>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std;using U=boost::multiprecision::uint256_t;using ll=long long;
int pc(U x){int n=0;for(int i=0;i<3;i++){n+=__builtin_popcountll((uint64_t)x);x>>=64;}return n;}
int tz(const U&x){return boost::multiprecision::lsb(x);}
struct H{size_t operator()(U x)const{uint64_t a=(uint64_t)x;x>>=64;uint64_t b=(uint64_t)x;x>>=64;return a^(b*0x9e3779b97f4a7c15ULL)^((uint64_t)x*0xbf58476d1ce4e5b9ULL);}};
int p,d,K,h;ll nodes,cap;vector<U> masks,adj[180],witness;unordered_set<U,H> memo[13];
bool rec(U left,int r){if(++nodes>cap)throw 1;if(!left)return true;int cnt=pc(left);if(!r||cnt>r*K)return false;if(memo[r].count(left))return false;
 int need=cnt-(r-1)*K;vector<U> opts;int best=10000;U t=left;
 while(t){int j=tz(t);t&=t-1;vector<U> now;for(const U&a:adj[j]){U m=a&left;if(pc(m)>=need)now.push_back(m);}if(now.empty()){memo[r].insert(left);return false;}if((int)now.size()<best){best=now.size();opts=move(now);if(best==1)break;}}
 if(cnt>r*(K-1)){int n=0;for(const U&m:masks)if((m&left)==m)++n;if(n<cnt-r*(K-1)){memo[r].insert(left);return false;}}
 sort(opts.begin(),opts.end(),[](const U&a,const U&b){int x=pc(a),y=pc(b);return x==y?a<b:x>y;});opts.erase(unique(opts.begin(),opts.end()),opts.end());
 for(const U&m:opts)if(rec(left&~m,r-1)){witness.push_back(m);return true;}memo[r].insert(left);return false;}
int main(int argc,char**argv){p=atoi(argv[1]);cap=atoll(argv[2]);d=19*p;K=p-1;vector<int> us;for(int a=1;a<=d/2;a++)if(gcd(a,d)==1)us.push_back(a);h=us.size();assert(h==9*K&&h<180);vector<U> bm(9);for(int i=0;i<h;i++){int z=us[i]%19;bm[min(z,19-z)-1]|=U(1)<<i;}U full=(U(1)<<h)-1;for(auto b:bm)assert(pc(b)==K);for(int u:us){U m=0;for(int i=0;i<h;i++){int x=u*us[i]%d;if(min(x,d-x)<p)m|=U(1)<<i;}assert(pc(m)==K);masks.push_back(m);for(int j=0;j<h;j++)if((m>>j)&1)adj[j].push_back(m);}
 // b=0 requires a p-multiple but no usable boundary pair; reserve it.
 // b=1,2: normalize one boundary class by a global unit. No need to
 // normalize other classes; all possibilities for second are tested.
 for(int b=0;b<=2;b++){nodes=0;witness.clear();for(auto&m:memo)m.clear();try{bool sat=false;if(b==0)sat=rec(full&~masks[0],9);if(b==1)sat=rec(full&~bm[0],9);if(b==2)for(int j=1;j<9;j++)if(rec(full&~(bm[0]|bm[j]),7)){sat=true;break;}cout<<p<<" "<<b<<" "<<(sat?"SAT":"UNSAT")<<" "<<nodes; if(sat&&b==0){U left=full&~masks[0];cout<<" 1";for(auto it=witness.rbegin();it!=witness.rend();++it){int i=0;while(i<h&&(masks[i]&left)!=*it)++i;assert(i<h);cout<<" "<<us[i];left&=~*it;}assert(!left&&witness.size()<=9);}cout<<endl;}catch(int){cout<<p<<" "<<b<<" UNKNOWN "<<nodes<<endl;}}
}
