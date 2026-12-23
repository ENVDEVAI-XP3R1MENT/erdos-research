// ISO C++17. Deterministic check of a complete set of dual inequalities.
// Compile with c++ -O3 -std=c++17 check_upper.cpp -o check_upper
#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <stdexcept>
#include <cstdint>
#include <string>
using namespace std;
void need(bool b, const char *msg){ if(!b) throw runtime_error(msg); }
vector<int> line(istream& in, int n){
    string s;
    need(bool(getline(in,s)) && s.size()<128,"bad or missing header");
    istringstream is(s);vector<int> out(n);
    for(int& t:out) need(bool(is>>t),"header field");
    is>>ws;need(is.eof(),"extra fields");
    return out;
}
void verify(const string&name) {
    ifstream in(name,ios::binary);
    need(in.good(),"input file");
    auto h=line(in,4);
    int k=h[0], m=h[1], t=h[2], count=h[3];
    need(k>=10 && k<=200 && 1<=m && m<=8000 && t==8,"limits");
    vector<int> p;
    for(int x=2;int(p.size())<k;++x){
        bool prime=true;
        for(int a=2;a*a<=x;++a) if(x%a==0){prime=false;break;}
        if(prime)p.push_back(x);
    }
    int L=1;
    for(int i=1;i<t;++i)L*=p[i];
    need(L==4849845,"period");
    const int half=(L+1)/2;
    int origin=0;
    while((2*origin+m-1)%L!=0)++origin;
    need(count>0 && count<=half,"count");
    int off=0,minslack=10000000,maxslack=0;
    vector<int> x,cap(p.back()); vector<unsigned char> wt(m);
    for(int rec=0;rec<count;++rec){
        auto a=line(in,3);
        int width=a[1],n=a[2];
        need(a[0]==off && width>=1 && width<=m && off+width<=half,"gap or overlap in range of starts");
        need(n>=1 && n<=m,"weight count");
        x.clear();
        for(int j=origin+off+width-1;j<origin+off+m;++j)
            if(gcd(j,L)==1) x.push_back(j);
        need(int(x.size())==n,"unexpected number of positions");
        in.read(reinterpret_cast<char*>(wt.data()),n);
        need(in.gcount()==n,"missing weights");
        int slack=accumulate(wt.begin(),wt.begin()+n,0);
        for(int i=t;i<k;++i){
            int q=p[i];
            fill(cap.begin(),cap.begin()+q,0);
            for(int j=0;j<n;++j)cap[x[j]%q]+=wt[j];
            slack-=*max_element(cap.begin(),cap.begin()+q);
        }
        need(slack>0,"invalid inequality");
        minslack=min(minslack,slack);maxslack=max(maxslack,slack);
        off+=width;
    }
    need(off==half && in.peek()==char_traits<char>::eof(),"incomplete range or trailing data");
    cout<<"VERIFIED k="<<k<<" p="<<p.back()<<" h<="<<2*m<<" Y<="<<2*m-1
        <<" period="<<L<<" checked_starts="<<off<<" records="<<count
        <<" slack="<<minslack<<".."<<maxslack<<"\n";
}
int main(int ac,char **av){
    try{
        need(ac>=2,"supply one or more certificate files");
        for(int i=1;i<ac;i++)verify(av[i]);
    }catch(const exception&e){cerr<<"ERROR: "<<e.what()<<'\n';return 1;}
}
