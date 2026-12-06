#include <bits/stdc++.h>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std;using U=boost::multiprecision::uint256_t;using ll=long long;
int pc(U x){int n=0;for(int i=0;i<3;i++){n+=__builtin_popcountll((uint64_t)x);x>>=64;}assert(!x);return n;}
int tz(const U&x){return boost::multiprecision::lsb(x);}
int p,d,K,h;ll nodes,cap;vector<int> us,chosen,witness;vector<U> masks,adj,bm;
bool rec(U left,U avail,int r){if(++nodes>cap)throw 1;if(!left){witness=chosen;return true;}if(!r||!avail)return false;int cnt=pc(left);U t=avail;int hist[180]={0},maxgain=0,gains[180];while(t){int i=tz(t);t&=t-1;int k=pc(left&masks[i]);gains[i]=k;if(!k){avail&=~(U(1)<<i);continue;}hist[k]++;maxgain=max(maxgain,k);}int s=0,k=r;for(int j=maxgain;j&&k;j--){int a=min(k,hist[j]);s+=j*a;k-=a;}if(s<cnt)return false;
 s=0;k=r-1;for(int j=maxgain;j&&k;j--){int a=min(k,hist[j]);s+=j*a;k-=a;}int need=cnt-s;
 if(need>1){t=avail;while(t){int i=tz(t);t&=t-1;if(gains[i]<need)avail&=~(U(1)<<i);}}
 U opts=0;int bc=999;t=left;while(t){int j=tz(t);t&=t-1;U a=adj[j]&avail;int c=pc(a);if(!c)return false;if(c<bc){bc=c;opts=a;if(c==1)break;}}
 vector<int> oo;while(opts){int i=tz(opts);opts&=opts-1;oo.push_back(i);}sort(oo.begin(),oo.end(),[&](int a,int b){return gains[a]>gains[b]||(gains[a]==gains[b]&&a<b);});
 for(int i:oo){avail&=~(U(1)<<i);chosen.push_back(i);if(rec(left&~masks[i],avail,r-1))return true;chosen.pop_back();}return false;}
int main(int argc,char**argv){p=atoi(argv[1]);cap=atoll(argv[2]);int start=atoi(argv[3]),end=atoi(argv[4]);d=p*p;K=(d-1)/19;for(int a=1;a<=d/2;a++)if(gcd(a,d)==1)us.push_back(a);h=us.size();assert(h==p*(p-1)/2&&h<180);adj.resize(h);bm.resize((p-1)/2);for(int i=0;i<h;i++){int z=us[i]%p;bm[min(z,p-z)-1]|=U(1)<<i;}U full=(U(1)<<h)-1,avail=full;for(auto b:bm)assert(pc(b)==p);for(int u:us){U m=0;for(int i=0;i<h;i++){int x=u*us[i]%d;if(min(x,d-x)<=K)m|=U(1)<<i;}assert(pc(m)==K);int i=masks.size();masks.push_back(m);for(int j=0;j<h;j++)if((m>>j)&1)adj[j]|=U(1)<<i;}
 for(int b=start;b<=end;b++){nodes=0;chosen.clear();witness.clear();int jused=-1;try{bool sat=false;U initial=full;int budget=11;if(b==0){chosen={0};initial=full&~masks[0];sat=rec(initial,avail&~U(1),10);}if(b==1){assert(p==19);initial=full&~bm[0];budget=10;sat=rec(initial,avail,budget);}if(b==2){assert(p==19);budget=8;for(int j=1;j<9;j++){initial=full&~(bm[0]|bm[j]);if(rec(initial,avail,budget)){sat=true;jused=j;break;}}}cout<<p<<" "<<b<<" "<<(sat?"SAT":"UNSAT")<<" "<<nodes;if(sat){U cover=0;if(b>=1)cover|=bm[0];if(b==2)cover|=bm[jused];for(int i:witness){cover|=masks[i];cout<<" "<<us[i];}assert(cover==full&&witness.size()<=budget);cout<<" boundary "<<jused;}cout<<endl;}catch(int){cout<<p<<" "<<b<<" UNKNOWN "<<nodes<<endl;}}
}
