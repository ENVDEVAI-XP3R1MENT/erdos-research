#define EMBED
#include "lp.cpp"
#include <omp.h>
struct Item { int offset,len; vector<uint8_t>w; };
int K,M,T,L,A;
atomic<int> attempts,ok,fail;
void work(Opt&s,int a,int b,vector<Item>&certs){
 auto P=surv(A+b-1,M+1-(b-a),T);
 s.prepare(P,T,K);
 int it=0;
 ++attempts;
 vector<uint8_t> sol;
 int limit=(b-a>10?80:(b-a>1?140:900));
 while(it<limit){
  ++it;
  s.sweep(it<=4?1.f:.92f);
  if(it>=10 && it%5==0&&s.bound(&sol)>0){
    certs.push_back({a,b-a,move(sol)});++ok;return;
  }
 }
 if(b-a<=1){
  ++fail;
  #pragma omp critical
  cerr<<"FAILED "<<a<<"\n";
  return;
 }
 int mid=(a+b)/2;
 work(s,a,mid,certs);
 work(s,mid,b,certs);
}
int main(int ac,char**av){
 if(ac!=8){cerr<<"k M prefix step limit(0=all) threads file\n";return 1;}
 init();K=atoi(av[1]);M=atoi(av[2]);T=atoi(av[3]);
 int S=atoi(av[4]),limit=atoi(av[5]),procs=atoi(av[6]);
 if(K>200||K<25||M<500||M>8000||T<5||T>8||S<=0||S>M||procs<1)return 1;
 L=1;for(int j=1;j<T;j++)L*=pr[j];
 A=((1-M)%2==0? (1-M)/2: (1-M+L)/2);
 A=(A+L)%L;
 int H=(L+1)/2;
 int jobs=(H+S-1)/S;
 if(limit>0)jobs=min(limit,jobs);
 vector<vector<Item>> all(jobs);
 double st=omp_get_wtime();
 cerr<<"L "<<L<<" A "<<A<<" jobs "<<jobs<<"\n";
 #pragma omp parallel num_threads(procs)
 {
  Opt u;
  #pragma omp for schedule(dynamic,2)
  for(int j=0;j<jobs;j++){
    work(u,j*S,min(H,j*S+S),all[j]);
    if(j%500==0)cerr<<j<<" of "<<jobs<<" "<<(omp_get_wtime()-st)<<" sec att "<<attempts<<" ok "<<ok<<" fail "<<fail<<endl;
  }
 }
 cerr<<"done "<<omp_get_wtime()-st<<" time "<<attempts<<" "<<ok<<" "<<fail<<endl;
 if(fail)return 2;
 ofstream out(av[7],ios::binary);
 out<<K<<" "<<M<<" "<<T<<" "<<ok<<"\n";
 for(auto&batch:all)for(auto&c:batch){
   out<<c.offset<<" "<<c.len<<" "<<c.w.size()<<"\n";
   out.write((const char*)c.w.data(),c.w.size());
 }
 if(!out)return 1;
}
