"""Keep the first few classes. Re-optimize subsequent classes by integer programming.
A separate checker validates all certificates with integer arithmetic only."""
from collections import defaultdict
import sys
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csc_matrix
from pathlib import Path
def read(path):
    lines=Path(path).read_text().splitlines()
    return [tuple(map(int,z.split())) for z in lines[1:]]
def interval(pp):
    def covered(i):return any(i%p==r for p,r in pp)
    start=stop=1
    while covered(start):start-=1
    while covered(stop):stop+=1
    return start,stop
def solve(pp,start,stop,t,sec=2.0):
    remaining=set(range(start+1,stop))
    for p,r in pp[:t]:remaining.difference_update(range(start+1+(r-start-1)%p,stop,p))
    rem=sorted(remaining)
    primes=[p for p,r in pp[t:]]
    # Pick any classes of size >=2 and use singletons for the uncovered positions.
    # Variables are choices of a class or sacrifices of one free prime per singleton.
    ix=[];iy=[];choices=[]
    for pi,p in enumerate(primes):
        sets=defaultdict(list)
        for i,j in enumerate(rem):sets[j%p].append(i)
        for r,v in sets.items():
            if len(v)<2:continue
            ix.extend(v+[len(rem)+pi]);iy.extend([len(choices)]*(len(v)+1))
            choices.append((p,r))
    L=len(choices);n=len(rem);P=len(primes)
    A=csc_matrix((np.ones(len(ix)+n),(ix+list(range(n)),iy+list(range(L,L+n)))),shape=(n+P,L+n))
    low=np.r_[np.ones(n),np.zeros(P)];high=np.r_[np.full(n,np.inf),np.ones(P)]
    ans=milp(np.ones(L+n),integrality=1,bounds=Bounds(0,1),constraints=LinearConstraint(A,low,high),
             options=dict(time_limit=sec,mip_rel_gap=0.0))
    if ans.x is None:return None,None
    if ans.fun>P+0.1:return None,round(ans.fun-P)
    take={p:r for i,(p,r) in enumerate(choices) if ans.x[i]>.5}
    rest=[p for p in primes if p not in take]
    for j in rem:
        if not any(j%p==r for p,r in take.items()):
            p=rest.pop();take[p]=j%p
    extra=pp[:t]+[(p,take.get(p,(start%p))) for p in primes]
    normalized=[(p,(a-start)%p) for p,a in extra]
    for j in range(1,stop-start):assert any(j%p==r for p,r in normalized)
    return normalized,0
def improve(path,t,sec,dirname):
    pp=read(path);K=len(pp);x,y=interval(pp)
    print('initial',path,x,y,y-x,flush=True)
    for step in range(100):
        a,b=interval(pp)
        a-=2*((step//2)%8+1) if step%2==0 else 0
        b+=2*((step//2)%8+1) if step%2==1 else 0
        new,loss=solve(pp,a,b,t,sec)
        if new:
            pp=new
            i,j=interval(pp)
            out=Path(dirname)/('ext%d_h%d_t%d.txt'%(K,j-i,t))
            print('ok',t,step,i,j,j-i,flush=True)
            out.write_text(f'{K} {j-i} {t} {step}\n'+''.join(f'{p} {(r-i)%p}\n' for p,r in pp))
        elif step%8==1:print('need',loss,'t',t,'step',step,flush=True)
        if step==15:break
if __name__=='__main__':improve(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4])
