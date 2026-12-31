"""Rebuild and audit polarity deletions. Uses only the Python standard library.

Coordinates in a field of order p^k are coded in the polynomial basis,
least significant coefficient first. No proof step needs this computation.
"""
import argparse
from collections import Counter
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIME_FILES = (233, 257, 281)
CASES = (9, 49, 73, 81, 89, 113, 121, 233, 257, 281, 289, 337, 353, 625)
EXTRA = (577, 593, 601, 617, 881)
# Monic irreducible polynomials, constant term first, leading 1 omitted.
EXT = {9:(3,(1,0)), 49:(7,(1,0)), 81:(3,(2,1,0,0)), 121:(11,(1,0)),
       289:(17,(-3,0)), 625:(5,(-2,0,0,0))}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def prime(q):
    return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))


class Field:
    def __init__(self, q):
        self.q = q
        rng = range(q)
        if prime(q):
            self.p = q
            self.plus = [[(x+y) % q for y in rng] for x in rng]
            self.mul = [[(x*y) % q for y in rng] for x in rng]
        else:
            p, mod = EXT[q]
            k = len(mod)
            self.p = p
            require(prime(p) and p**k == q, "bad field parameters")
            basis = [p**i for i in range(k)]
            cs = [[(x//a) % p for a in basis] for x in rng]

            def add(x,y):
                return sum((a+b) % p * c for a,b,c in zip(x,y,basis))

            def multiply(x,y):
                h = [0]*(2*k-1)
                for i,a in enumerate(x):
                    for j,b in enumerate(y):
                        h[i+j] += a*b
                for j in range(2*k-2,k-1,-1):
                    for i,c in enumerate(mod):
                        h[j-k+i] -= c*h[j]
                return sum(c % p * a for c,a in zip(h,basis))
            self.plus = [[add(x,y) for y in cs] for x in cs]
            self.mul = [[multiply(x,y) for y in cs] for x in cs]
        # Each nonzero residue has an inverse, also checking the quotient field.
        self.inv = [None]+[self.mul[x].index(1) for x in range(1,q)]
        self.neg = [row.index(0) for row in self.plus]
        self.sq = [self.mul[x][x] for x in rng]
        self.squares = set(self.sq[1:])
        require(0 not in self.squares and len(self.squares)*2==q-1, "field")


def build(F):
    q,p = F.q,F.p
    require(q % 8 == 1, "wrong residue class")
    add,m,inv,neg,sq = F.plus,F.mul,F.inv,F.neg,F.sq
    i = sq.index(neg[1])
    v = next((s for s in range(q) if sq[sq[s]] == 2), None)
    require(v is not None, "2 is not a fourth power")
    r = m[add[1][i]][inv[sq[v]]]
    c0 = inv[2]
    u = m[i][sq[v]]
    D = {s for s in range(q) if add[sq[s]][neg[1]] in F.squares}
    if p == 11:
        r = m[3][i]
        A = {2,neg[2],4,neg[4]}
        Y = {0,m[2][i],neg[m[2][i]],m[5][i],neg[m[5][i]]}
    elif p == 3:
        A,Y = {0},{i,neg[i]}
    else:
        A = {s for s in range(q) if sq[s] in {0,add[c0][u],add[c0][neg[u]]}}
        Y = {s for s in range(q) if sq[s] in {c0,2,neg[1]}}
    B = D-Y
    require(A <= D and Y <= D and len(A)+len(B)==(q-5)//2, "size/types")
    require(sq[r] not in (0,1,neg[1]), "degenerate secants")
    c=m[add[r][inv[r]]][c0]
    require(c!=0, "orthogonal poles")
    for E,H in ((A,B),(B,A)):
        for s in E-{0}:
            require(inv[s] in E or m[c][inv[s]] in H, "line loss")
    # Every outside absolute point with nonzero parameter must be covered.
    for x in range(1,q):
        if x in (1,neg[1],r,neg[r]):
            continue
        a = m[add[x][inv[x]]][c0]
        b = m[add[m[x][inv[r]]][m[r][inv[x]]]][c0]
        require((a in A)+(b in B)==1, "absolute incidence")
    # Projective index of [X:Y:Z] after normalizing the first nonzero entry.
    # P_a(s) = [1:a^(-2):s/a], pole = [1:-a^(-2):0].
    removed = {q*q+q}
    for a,E in ((1,A),(r,B)):
        slope = sq[inv[a]]
        removed.add(q*neg[slope])
        removed.update(q*slope + m[s][inv[a]] for s in range(q) if s not in E)
    require(len(removed)==(3*q+11)//2, "wrong deletion count")
    return removed,(i,v,r,len(A),len(B))


def degrees(F, removed):
    """Count losses via the polars of the deleted points. No graph search."""
    q = F.q
    m,add,neg,sq = F.mul,F.plus,F.neg,F.sq
    top = q*q+q
    require(top in removed and all(0<=x<q*q or x==top for x in removed), "index")
    # For x=[1:y:z] removed, the polar contains [1:2zt-y:t] and [0:2z:1].
    loss = [0]*(top+1)
    for index in removed-{top}:
        y,z = divmod(index,q)
        twoz = add[z][z]
        for t,prod in enumerate(m[twoz]):
            loss[q*add[prod][neg[y]]+t] += 1
        if twoz:
            loss[q*q+F.inv[twoz]] += 1
        else:
            loss[top] += 1
    # [0:0:1] has polar Z=0.
    for j in range(0,q*q+1,q):
        loss[j] += 1
    require(sum(loss)==len(removed)*(q+1), "polar size")
    counts=Counter()
    for index in range(top):
        if index in removed:
            continue
        y,z = divmod(index,q)
        absolute = (y==sq[z]) if y<q else (z==0)
        counts[q+1-int(absolute)-loss[index]] += 1
    return counts


def certificate(q,S):
    return str(q)+'\n'+' '.join(map(str,sorted(S)))+'\n'


def audit(q,emit=False):
    F=Field(q)
    S,params=build(F)
    counts=degrees(F,S)
    t=(q+7)//2
    M=q*q-t
    n=M-q
    require(M%2==1 and q%2==1 and M-1<(q+1)*(q-1), "upper bound")
    require(sum(counts.values())==M-1 and min(counts)>=q-1, "lower bound")
    total=sum(k*v for k,v in counts.items())
    require(total%2==0 and M-2-min(counts)<=n-1, "degree sum or complement")
    if q in PRIME_FILES:
        filename=ROOT/'witnesses'/f'q{q}.txt'
        if emit:
            with filename.open('x',encoding='ascii',newline='\n') as out:
                out.write(certificate(q,S))
        require(filename.read_text(encoding='ascii')==certificate(q,S), "witness mismatch")
    print(f'{q},{params[0]},{params[1]},{params[2]},{params[3]},{params[4]},'
          f'{n},{M},{len(S)},{M-1},{min(counts)},{M-2-min(counts)},{total//2},'
          f'{counts[q-1]},{counts[q]},{counts[q+1]}',flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--extra', action='store_true',help='include five more primes')
    ap.add_argument('--emit', action='store_true',help='create missing prime files in an empty witnesses directory')
    ap.add_argument('--one',type=int,help='check one field, e.g. 233')
    args=ap.parse_args()
    print('q,i,v,r,size_A,size_B,n,M,deleted,N,min_degree,max_blue,edges,d_qminus1,d_q,d_qplus1')
    for q in ((args.one,) if args.one else sorted(CASES+(EXTRA if args.extra else ()))):
        audit(q,args.emit)
