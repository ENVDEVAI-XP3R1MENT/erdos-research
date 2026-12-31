"""Check the intermediate orders, the q=13 obstruction and the older binary examples."""
from itertools import combinations
from verify import Field, require, CASES, EXTRA, build


def intermediate(F):
    q=F.q
    S,(i,v,r,_,_)=build(F)
    original=len(S)
    m,add,neg,sq,inv=F.mul,F.plus,F.neg,F.sq,F.inv
    top=q*q+q
    elts={a:{s:q*sq[inv[a]]+m[s][inv[a]] for s in range(q)} for a in (1,r)}
    prefix=[elts[a][0] for a in elts if elts[a][0] in S]+[top]
    pairs=[]
    singles=[]
    used=set(prefix)
    for a,idx in elts.items():
        for s,x in idx.items():
            if s in (0,1,neg[1]) or x not in S or x in used:
                continue
            y=idx[inv[s]]
            block={x,y}&S
            used.update(block)
            if len(block)==1: singles.append(block)
            else: pairs.append(block)
    # The common point [0:0:1], or [1:Y:Z]. S has no X=0,Y=1.
    def orth(x,y):
        if x==y==top: return False
        if x==top or y==top:
            return (x if y==top else y)%q==0
        a,b=divmod(x,q)
        c,d=divmod(y,q)
        return add[a][c]==m[2][m[b][d]]
    def valid(block,absent):
        for x in block:
            cost=sum(orth(x,y) for y in absent-block)
            absolute=orth(x,x)
            require(q+1-int(absolute)-cost>=q-1,"restoration")
    # Check each chain prefix in order and all remaining blocks against the
    # original missing set minus just the block, without relying on others.
    missing=set(S)
    for x in prefix:
        valid({x},missing)
        missing.remove(x)
    for block in singles+pairs:
        valid(block,S)
    sizes=set(range(len(prefix)+1))
    for block in singles+pairs:
        sizes |= {k+len(block) for k in sizes}
    require(sizes==set(range(original-6+1)),"missing intermediate size")
    N=top+1-original
    require(N+max(sizes)==q*q+q-5,"end order")
    print(f'PASS q={q} range={N}..{N+max(sizes)} prefix={len(prefix)} '
          f'singletons={len(singles)} pairs={len(pairs)}')


def obstruction13():
    # Equality in the incidence bound forces the two poles to be deleted
    # off both lines. Normalize the first secant. Allow ANY four points
    # of the line union to survive, including absolutes or the intersection.
    p=13
    points=[(1,y,z) for y in range(p) for z in range(p)]
    points += [(0,1,z) for z in range(p)]+[(0,0,1)]
    def orth(a,b):
        x,y,z=a
        u,v,w=b
        return (x*v+y*u-2*z*w)%p==0
    masks=[sum(1<<j for j,b in enumerate(points)
               if i!=j and orth(a,b)) for i,a in enumerate(points)]
    def valid(kept):
        for i,mask in enumerate(masks):
            if ((kept>>i)&1) and (kept&mask).bit_count()<12:
                return False
        return True
    count=success=0
    # Slopes a^(-2) run over all nonzero squares, excluding 1 and -1.
    for slope in sorted({x*x%p for x in range(1,p)}-{1,p-1}):
        lines=[i for i,(x,y,z) in enumerate(points) if (y-x)*(y-slope*x)%p==0]
        poles=[points.index((1,(-s)%p,0)) for s in (1,slope)]
        outside=((1<<len(points))-1)^sum(1<<x for x in lines+poles)
        require(outside.bit_count()==154 and len(lines)==27, "normal form")
        for a,b,c,d in combinations(lines,4):
            count+=1
            success+=int(valid(outside | (1<<a) | (1<<b) | (1<<c) | (1<<d)))
    require(count==70200 and success==0,"unexpected two-line survivor set")
    print(f'PASS q=13 normalized_subsets={count} valid={success} scope=two-lines-and-poles')


def binary(k,polynomial):
    # The older, separate XP3R1MENT proposal in characteristic two.
    q=2**k
    def mul(x,y):
        z=0
        while x:
            if x&1: z^=y
            x>>=1
            y<<=1
            if y&q: y ^= polynomial
        return z
    times=[[mul(x,y) for y in range(q)] for x in range(q)]
    require(all(len(set(row))==q for row in times[1:]),'bad modulus')
    for h in (2,3):
        N=q*(q-1)+h
        g=[set() for _ in range(N)]
        for a in range(1,q):
            for b in range(q):
                v=(a-1)*q+b
                for c in range(1,q):
                    g[v].add((c-1)*q+(b^times[a][c]))
                if a<=h:
                    j=N-h+a-1
                    g[v].add(j)
                    g[j].add(v)
        require(min(map(len,g))==q-1, 'binary degree')
        # A repeated endpoint of nonreturning paths is equivalent to a C4.
        for u,row in enumerate(g):
            seen=set()
            require(u not in row, 'loop')
            for v in row:
                require(u in g[v], 'asymmetry')
                others=g[v]-{u}
                require(seen.isdisjoint(others), 'binary C4')
                seen.update(others)
        e=sum(map(len,g))//2
        print(f'PASS old q={q} added={h} N={N} edges={e} min_degree={q-1} C4=0')


if __name__=='__main__':
    for q in sorted(CASES+EXTRA):
        intermediate(Field(q))
    obstruction13()
    for k,poly in [(3,0b1011),(4,0b10011),(5,0b100101),(6,0b1000011)]:
        binary(k,poly)
