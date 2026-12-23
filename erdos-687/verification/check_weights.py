"""Independent replay with NumPy. Uses integral sums only. Pass k150.bin, k200.bin or both."""
from pathlib import Path
import sys, numpy as np
def need(flag,msg):
    if not flag:raise ValueError(msg)
def verify(name):
    with open(name,'rb') as f:
        k,m,t,nrec=map(int,f.readline().split())
        need((k,m,t) in {(150,3349,8),(200,5899,8)},'unexpected scope')
        sieve=bytearray([1])*1300
        for i in range(2,37):
            if sieve[i]:sieve[i*i::i]=bytes(len(range(i*i,1300,i)))
        P=[i for i in range(2,len(sieve)) if sieve[i]][:k]
        period=int(np.prod(P[1:t]))
        count=(period+1)//2
        origin=(1-m)*pow(2,-1,period)%period
        # Indicator for position a on an absolute line, in coordinates relative to the origin.
        ok=np.ones(count+m,dtype=bool)
        for p in P[1:t]:ok[(-origin)%p::p]=False
        slots=np.flatnonzero(ok)
        upto=0;minslack=10**8;maxslack=0
        for rec in range(nrec):
            a,width,n=map(int,f.readline().split())
            need(upto==a and 1<=width<=m and a+width<=count,'partition')
            upto+=width
            l,r=np.searchsorted(slots,(upto-1,a+m))
            need(r-l==n and n>0,'board size')
            w=np.frombuffer(f.read(n),dtype='uint8').astype('int32')
            need(len(w)==n,'truncated')
            # A translation permutes the buckets, preserving their maximum.
            cols=slots[l:r]-a
            full=np.zeros(m,dtype='int32')
            full[cols]=w
            mass=int(w.sum())
            for p in P[t:]:
                # Direct arithmetic progressions. Group by reshaping the prefix, then add the remainder.
                b=m//p*p
                z=full[:b].reshape(-1,p).sum(axis=0,dtype='int32')
                z[:m-b]+=full[b:]
                mass-=int(z.max())
            need(mass>0,('bad dual',rec))
            minslack=min(minslack,mass);maxslack=max(maxslack,mass)
        need(upto==count and f.read()==b'','range or trailing data')
    print(f'OK k={k} m={m} h<={2*m} records={nrec} min_slack={minslack} max_slack={maxslack}',flush=True)
if __name__=='__main__':
    files=sys.argv[1:] or [Path(__file__).resolve().parents[1]/f'certificates/upper/k{k}.bin' for k in (150,200)]
    need(len(files)>0,'no weights')
    for file in files:verify(file)
