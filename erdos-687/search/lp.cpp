#include <bits/stdc++.h>
using namespace std;
int pr[1400];
void init(){
 int s=0;
 for(int a=2;s<1300;a++){
  int b=2;for(;b*b<=a && a%b;++b);
  if(b*b>a)pr[s++]=a;
 }
}
struct Row{int lo,hi; float x;};
struct Part{int a,b,maxlen;};
struct Opt{
 int k,N; vector<int> obs;
 vector<Row> R;vector<Part> parts; vector<int> I;
 vector<float> w,h,y,z;
 void prepare(vector<int>&xx,int t,int K){
  int n=xx.size();N=n;k=K;
  I.clear();R.clear();parts.clear();R.reserve(125000);I.reserve(n*(k-t));parts.reserve(k);
  for(int i=t;i<k;i++){
   int p=pr[i];
   int a=(int)R.size();
   int count[2048]={},start[2048],hi=0;
   for(int s:xx){int u=s%p; count[u]++;hi=max(hi,count[u]);}
   int b=(int)I.size();
   for(int j=0;j<p;j++)if(count[j]>=1){
    start[j]=b;
    R.push_back({b,b+count[j],0});
    b+=count[j];
   }
   I.resize(b);
   for(int j=0;j<n;j++)I[start[xx[j]%p]++]=j;
   parts.push_back({a,(int)R.size(),hi});
  }
  w.assign(n,1);h.resize(n);y.resize(R.size());z.resize(R.size());
 }
 // Coordinate descent with upper truncation
 float sweep(float omega){
  float gap=0;
  for(auto [a,b,M]:parts){
   float T=-1e5f;
   int lmax=a;
   for(int r=a;r<b;r++){
    auto [l,h,x]=R[r];
    float sum=0;
    for(int j=l;j<h;j++)sum+=w[I[j]];
    y[r]=sum+x*(h-l);
    if(y[r]>T)T=y[r],lmax=r;
   }
   T-=(R[lmax].hi-R[lmax].lo);
   for(int iter=0;iter<12;iter++){
     float total=0,wt=0;int h=0;
     for(int r=a;r<b;r++)if(y[r]>T){
       float a1=1.f/(R[r].hi-R[r].lo);
       total+=(y[r]-T)*a1;wt+=a1;
     }
     if(wt<=0||total<1.00001f)break;
     T+=(total-1)/wt;
   }
   for(int r=a;r<b;r++){
    auto [l,h,x]=R[r];
    float x1=max(0.f,y[r]-T)/(h-l);
    if(x==0 && x1==0)continue;
    float dx=(x1-x)*omega;
    R[r].x=x+dx;
    for(int j=l;j<h;j++)w[I[j]]-=dx;
   }
  }
  return gap;
 }
 float bound(vector<uint8_t>*dst=nullptr){
  int res=0;
  float mx=*max_element(w.begin(),w.end()); if(mx<=1e-7f)return -999;
  for(int i=0;i<N;i++){
   int q=max(0,int(0.5f+255.f*(w[i]/mx))); h[i]=q;
   res+=q;
  }
  for(auto [a,b,m]:parts){
   int best=0;
   for(int r=a;r<b;r++){
    auto &u=R[r];
    int v=0;
    for(int j=u.lo;j<u.hi;j++)v+=int(h[I[j]]);
    best=max(best,v);
   }
   res-=best;
  }
  if(res>0 && dst)dst->assign(h.begin(),h.end());
  return res/255.f;
 }
};
vector<int> surv(int pos,int M,int t){
 vector<int>X;
 for(int z=pos;z<pos+M;++z){
  bool ok=true;for(int j=1;j<t;j++)if(!(z%pr[j])){ok=false;break;}
  if(ok)X.push_back(z);
 }
 return X;
}
#ifndef EMBED
int main(int argc,char**argv){
 init();Opt A;
 int k=atoi(argv[1]),M=atoi(argv[2]),t=atoi(argv[3]),beg=atoi(argv[4]);float omega=atof(argv[5]);
 for(int s=0;s<4;s++){
  auto X=surv(beg+45617*s,M,t);clock_t start=clock();
  A.prepare(X,t,k);cout<<X.size()<<" "<<A.bound();
  for(int i=1;i<=60;i++){
   A.sweep(i<=3?1:omega);
   if(i<=6 || i%10==0)cout<<" "<<i<<":"<<setprecision(3)<<A.bound();
  }
  cout<<" time="<<(clock()-start)*1e-6<<endl;
 }
}
#endif
