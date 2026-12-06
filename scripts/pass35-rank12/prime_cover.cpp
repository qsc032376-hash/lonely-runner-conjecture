#include <bits/stdc++.h>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std; using U=boost::multiprecision::uint1024_t; using ll=long long;
int pc(U x){int n=0;for(int i=0;i<16&&x;i++){n+=__builtin_popcountll((uint64_t)x);x>>=64;}return n;}
int tz(const U&x){return boost::multiprecision::lsb(x);}
int d,K,h,n,nb;ll nodes=0,cap;vector<int> us,req,witness,chosen;vector<U> masks,adj;U evenmask;int best=999;
// Every child permanently excludes earlier alternatives for the selected point.
// Top-r gain bound and per-point available-candidate counts are exact.
bool rec(U left,U avail,int r,int e){if(++nodes>cap)throw 1;if(!left){witness=chosen;return true;}if(!r||!avail)return false;int cnt=pc(left);best=min(best,cnt);U t=avail;int hist[1024]={0},maxgain=0;int gains[1024];while(t){int i=tz(t);t&=t-1;if(e==0&&((evenmask>>i)&1)){avail&=~(U(1)<<i);continue;}int k=pc(left&masks[i]);gains[i]=k;if(!k){avail&=~(U(1)<<i);continue;}hist[k]++;maxgain=max(maxgain,k);}int s=0,k=r;for(int j=maxgain;j&&k;j--){int a=min(k,hist[j]);s+=j*a;k-=a;}if(s<cnt)return false;
 int need=cnt-(s-maxgain); // not used: use upper bound for r-1 masks
 s=0;k=r-1;for(int j=maxgain;j&&k;j--){int a=min(k,hist[j]);s+=j*a;k-=a;}need=cnt-s;
 if(need>1){t=avail;while(t){int i=tz(t);t&=t-1;if(gains[i]<need)avail&=~(U(1)<<i);}}
 U opts=0;int bc=999;t=left;while(t){int j=tz(t);t&=t-1;U a=adj[j]&avail;int c=pc(a);if(!c)return false;if(c<bc){bc=c;opts=a;if(c==1)break;}}
 vector<int> oo;while(opts){int i=tz(opts);opts&=opts-1;oo.push_back(i);}sort(oo.begin(),oo.end(),[&](int a,int b){return gains[a]>gains[b]||(gains[a]==gains[b]&&a<b);});
 for(int i:oo){U bit=U(1)<<i;avail&=~bit;chosen.push_back(i);if(rec(left&~masks[i],avail,r-1,e-int((evenmask>>i)&1)))return true;chosen.pop_back();}
 return false;}
int main(int argc,char**argv){d=atoi(argv[1]);K=atoi(argv[2]);cap=atoll(argv[3]);for(int i=4;i<argc;i++)req.push_back(atoi(argv[i]));h=d/2;nb=h+req.size();assert(nb<1024);adj.resize(nb);for(int u=1;u<=h;u++){U m=0;for(int a=1;a<=h;a++){int x=a*u%d;if(min(x,d-x)<=K)m|=U(1)<<(a-1);}for(int j=0;j<(int)req.size();j++)if(u%req[j]==0)m|=U(1)<<(h+j);int i=us.size();us.push_back(u);masks.push_back(m);if(d%2==0&&u%2==0)evenmask|=U(1)<<i;for(int j=0;j<nb;j++)if((m>>j)&1)adj[j]|=U(1)<<i;}n=us.size();U full=(U(1)<<nb)-1,avail=(U(1)<<n)-1;try{bool sat=false;if(req.empty()){chosen={0};sat=rec(full&~masks[0],avail&~U(1),11,10);}else{int f=req.back();for(int g=f;g<d;g+=f)if(d%g==0){chosen={g-1};sat=rec(full&~masks[g-1],avail&~(U(1)<<(g-1)),11,10-int((evenmask>>(g-1))&1));if(sat)break;}}cout<<d<<" "<<(sat?"SAT":"UNSAT")<<" "<<nodes;if(sat){U cover=0;int ev=0;for(int i:witness){cover|=masks[i];ev+=int((evenmask>>i)&1);cout<<" "<<us[i];}assert(cover==full&&witness.size()<=12&&ev<=10);}cout<<"\n";}catch(int){cout<<d<<" UNKNOWN "<<nodes<<"\n";}}
