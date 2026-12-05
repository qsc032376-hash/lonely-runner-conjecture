// C++17 exact bounded LRC hitting-set search with disjoint-edge packing.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std; using U=__uint128_t; struct Hash{size_t operator()(U x)const{return hash<uint64_t>{}(uint64_t(x)) ^ (hash<uint64_t>{}(uint64_t(x>>64))*0x9e3779b97f4a7c15ULL);}};
vector<U> E; unordered_set<U,Hash> failed; uint64_t nodes=0,packing=0; int K=19; bool stopped=false; chrono::steady_clock::time_point deadline;
int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
bool hit(U s,int k){++nodes;if((nodes&16383)==0 && chrono::steady_clock::now()>deadline){stopped=true;return true;} if(failed.count(s))return false; U branch=0, unionpack=0; int n=0; bool any=false; for(U e:E)if(!(s&e)){if(!any){branch=e;any=true;}if(!(e&unionpack)){unionpack|=e;if(++n>k){++packing;return false;}}} if(!any)return true;if(k==0||branch==0)return false;while(branch){U bit=branch&-branch;branch-=bit;if(hit(s|bit,k-1))return true;} if(failed.size()<5000000)failed.insert(s);return false;}
int main(int argc,char**argv){int B=argc>1?stoi(argv[1]):40;int seconds=argc>2?stoi(argv[2]):10;if(B<19||B>127)return 2;set<pair<int,int>> times; for(int v=1;v<=B;v++)for(int j=0;j<v;j++){int a=20*j+1,b=20*v,g=gcd(a,b);times.emplace(a/g,b/g);}vector<U> raw;for(auto [a,b]:times){U e=0;for(int v=1;v<=B;v++){int r=v*a%b;if(20*min(r,b-r)<b)e|=U(1)<<(v-1);}raw.push_back(e);}sort(raw.begin(),raw.end(),[](U a,U b){return pc(a)!=pc(b)?pc(a)<pc(b):a<b;});for(U e:raw){bool redundant=false;for(U f:E)if((e&f)==f){redundant=true;break;}if(!redundant)E.push_back(e);}deadline=chrono::steady_clock::now()+chrono::seconds(seconds);bool possible=hit(0,K);cout<<"B="<<B<<" status="<<(stopped?"TIME_LIMIT":possible?"INCONCLUSIVE":"PASS")<<" nodes="<<nodes<<" packing_prunes="<<packing<<" times="<<times.size()<<" edges="<<E.size()<<"\n";return stopped||possible?1:0;}
