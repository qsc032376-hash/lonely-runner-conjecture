#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr int W=16, H=1024;
struct Bits{
 array<U,W> a{};
 void set(int i){a[i/64]|=U(1)<<(i%64);}
 void del(int i){a[i/64]&=~(U(1)<<(i%64));}
 bool test(int i)const{return a[i/64]>>(i%64)&1;}
 int count()const{int r=0;for(auto x:a)r+=__builtin_popcountll(x);return r;}
 bool empty()const{for(auto x:a)if(x)return false;return true;}
 Bits operator&(const Bits&b)const{Bits c;for(int i=0;i<W;i++)c.a[i]=a[i]&b.a[i];return c;}
 Bits minus(const Bits&b)const{Bits c;for(int i=0;i<W;i++)c.a[i]=a[i]&~b.a[i];return c;}
 template<class F>void each(F f)const{for(int j=0;j<W;j++){U x=a[j];while(x){int i=__builtin_ctzll(x);x&=x-1;f(64*j+i);}}}
};
int p,K,h,budget; long long nodes=0,cap;vector<Bits>M,A;vector<int>chosen,witness;
bool search(Bits left,Bits avail,int r){
 if(++nodes>cap)throw 1;
 if(left.empty()){witness=chosen;return true;}
 if(r==0||avail.empty())return false;
 int count=left.count(); if(count>r*K)return false;
 // The r largest marginal gains give a safe upper bound, even with overlaps.
 array<int,H> gain{},hist{};
 int mx=0;
 avail.each([&](int i){int g=(M[i]&left).count();gain[i]=g;if(!g)avail.del(i);else{hist[g]++;mx=max(mx,g);}});
 int top=0,n=r-1;for(int g=mx;g>0&&n>0;g--){int z=min(n,hist[g]);top+=z*g;n-=z;}
 if(top+mx<count)return false; // upper bound allowing repeated largest gain
 int need=count-top; if(need>1)avail.each([&](int i){if(gain[i]<need)avail.del(i);});
 Bits options;int best=H+1;
 left.each([&](int j){if(best==0)return;Bits c=A[j]&avail;int q=c.count();if(q<best){best=q;options=c;}});
 if(best==0)return false;
 vector<int> order;options.each([&](int i){order.push_back(i);});
 sort(order.begin(),order.end(),[&](int a,int b){return gain[a]!=gain[b]?gain[a]>gain[b]:a<b;});
 for(int i:order){avail.del(i);chosen.push_back(i);if(search(left.minus(M[i]),avail,r-1))return true;chosen.pop_back();}
 return false;
}
int main(int argc,char**argv){assert(argc==5);p=stoi(argv[1]);K=stoi(argv[2]);budget=stoi(argv[3]);cap=stoll(argv[4]);h=max(1,(p-1)/2);assert(h<H&&K<h);M.resize(h);A.resize(h);Bits full;for(int i=0;i<h;i++)full.set(i);
 for(int i=0;i<h;i++)for(int j=0;j<h;j++){int x=(i+1)*(j+1)%p;if(min(x,p-x)<=K){M[i].set(j);A[j].set(i);}}
 try{chosen={0};Bits avail=full;avail.del(0);bool ok=search(full.minus(M[0]),avail,budget-1);cout<<p<<" "<<(ok?"SAT":"UNSAT")<<" "<<nodes;if(ok){Bits l=full;for(int i:witness){l=l.minus(M[i]);cout<<" "<<i+1;}assert(l.empty()&&int(witness.size())<=budget);}cout<<"\n";}catch(int){cout<<p<<" UNKNOWN "<<nodes<<"\n";}
}
