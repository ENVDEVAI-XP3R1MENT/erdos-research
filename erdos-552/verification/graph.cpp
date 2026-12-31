// Graph check for the three supplied prime-field witnesses.
// This program knows only point indices, the bilinear form and the target.
// It neither uses the two secants nor assumes a graph is C4-free.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using i64 = int64_t;
struct Point {int x,y,z;};
void check(bool condition,const char *message){
    if(!condition) throw runtime_error(message);
}

void verify(const char *path){
    ifstream in(path);
    int q=0;
    check(bool(in>>q) && (q==233 || q==257 || q==281),"unexpected q");
    for(int k=2;k*k<=q;++k) check(q%k!=0,"nonprime");
    int t=(q+7)/2, M=q*q-t, n=M-q, N=M-1, total=q*q+q+1;
    check((q%2==1) && (M%2==1) && (M-1<(q-1)*(q+1)),"upper hypotheses");
    vector<bool> erased(total);
    int id;
    for(int j=0;j<total-N;j++){
        check(bool(in>>id) && id>=0 && id<total,"invalid or missing index");
        check(!erased[id],"duplicate index");
        erased[id]=true;
    }
    in>>ws;
    check(in.eof(),"trailing input");
    vector<Point> points;
    for(int a=0;a<total;a++){
        if(erased[a]) continue;
        if(a<q*q) points.push_back({1,a/q,a%q});
        else if(a<q*q+q)points.push_back({0,1,a-q*q});
        else points.push_back({0,0,1});
    }
    check(int(points.size())==N,"wrong number of survivors");
    vector<vector<int>> g(N);
    for(auto &r:g) r.reserve(q+1);
    i64 edges=0;
    // Each unordered pair is tested once. The graph has no loops.
    for(int a=0;a<N;a++){
        Point p=points[a];
        for(int b=a+1;b<N;b++){
            Point u=points[b];
            if((p.x*u.y+p.y*u.x-2*p.z*u.z)%q) continue;
            g[a].push_back(b);
            g[b].push_back(a);
            ++edges;
        }
    }
    int delta=N;
    i64 expected=0;
    array<int,3> hist{};
    for(auto &r:g){
        int d=int(r.size());
        delta=min(delta,d);
        check(d>=q-1 && d<=q+1,"degree out of range");
        hist[d-q+1]++;
        expected+=i64(d)*(d-1)/2;
    }
    check(N-1-delta<n,"blue star exists");
    // From a, enumerate all a-b-c with c>a. A duplicate c for this
    // fixed a is equivalent to two distinct common neighbors of a,c.
    vector<int> stamp(N,-1);
    i64 tested=0;
    for(int a=0;a<N;a++){
        for(int b:g[a]){
            auto &row=g[b];
            for(auto it=upper_bound(row.begin(),row.end(),a); it!=row.end(); ++it){
                int c=*it;
                check(stamp[c]!=a,"a four-cycle was found");
                stamp[c]=a;
                ++tested;
            }
        }
    }
    check(tested==expected && tested<=i64(N)*(N-1)/2,"bad path count");
    cout<<"PASS q="<<q<<" n="<<n<<" M="<<M<<" N="<<N
        <<" pairs="<<i64(N)*(N-1)/2<<" edges="<<edges<<" delta="<<delta
        <<" max_blue="<<N-1-delta<<" degree_counts="<<hist[0]<<","<<hist[1]<<","<<hist[2]
        <<" two_edge_paths="<<tested<<" repeated_pairs=0\n"<<flush;
}

int main(int argc,char** argv){
    try{
        check(argc>=2,"usage: graph witness.txt [...]");
        for(int i=1;i<argc;i++) verify(argv[i]);
    }catch(const exception& e){
        cerr<<"FAIL "<<e.what()<<'\n';
        return 1;
    }
}
