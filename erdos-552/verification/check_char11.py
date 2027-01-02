"""Compare the two rules of Sections 3.1 and 3.3 at q = 121.

Internal diagnostic added in v0.1.3. This script enumerates neighbours
directly, then compares the resulting histogram with the v0.1.2 counts.
Run with Python 3.10 or later. No inputs or third-party modules are needed.
"""
from collections import Counter


def require(condition, message):
    if not condition:
        raise ValueError(message)


# F_121 = F_11[j] / (j^2 + 1). The element a + bj is encoded as a + 11b.
# In particular, the parameters 5 and 6 below are +5 and -5 in F_11.
P = 11
Q = P * P
FIELD = range(Q)


def add(x, y):
    b, a = divmod(x, P)
    d, c = divmod(y, P)
    return (a + c) % P + P * ((b + d) % P)


def multiply(x, y):
    b, a = divmod(x, P)
    d, c = divmod(y, P)
    return (a*c - b*d) % P + P * ((a*d + b*c) % P)


PLUS = [[add(x, y) for y in FIELD] for x in FIELD]
TIMES = [[multiply(x, y) for y in FIELD] for x in FIELD]
SQ = [TIMES[x][x] for x in FIELD]
INV = [None] + [TIMES[x].index(1) for x in range(1, Q)]
SQUARES = set(SQ[1:])
D = {s for s in FIELD if PLUS[SQ[s]][P-1] in SQUARES}


def survivors(r, first, second):
    """Affine survivors [1:y:z]. All [0:1:z] survive, [0:0:1] is removed."""
    require(SQ[r] not in (0, 1, P-1), "degenerate lines")
    require(first <= D and second <= D, "bad parameter type")
    points = {(y, z) for y in FIELD for z in FIELD}
    for a, kept in ((1, first), (r, second)):
        # P_a(s) = [1:a^(-2):s/a] and p_a = [1:-a^(-2):0].
        slope = SQ[INV[a]]
        points.remove((TIMES[P-1][slope], 0))
        for s in FIELD:
            if s not in kept:
                points.remove((slope, TIMES[s][INV[a]]))
    require(len(points) + Q == Q*Q - (Q+9)//2, "wrong graph order")
    return points


def census(points):
    """Count surviving points on each polar, excluding the vertex itself."""
    histogram = Counter()
    deficient = []
    for y, z in points:
        # beta([1:y:z], [1:u:t]) = 0 iff u = 2zt - y.
        neg_y = TIMES[P-1][y]
        two_z = PLUS[z][z]
        degree = sum((PLUS[w][neg_y], t) in points
                     for t, w in enumerate(TIMES[two_z]))
        # If z != 0, the polar also meets [0:1:1/(2z)].
        degree += int(z != 0) - int(y == SQ[z])
        histogram[degree] += 1
        if degree < Q - 1:
            deficient.append((y, z, degree))
    for z in FIELD:
        if z:
            # For [0:1:z], count [0:1:0] and all affine points with t=1/(2z).
            t = INV[PLUS[z][z]]
            degree = 1 + sum((y, t) in points for y in FIELD)
        else:
            # On X=0, [0:0:1] is deleted and [0:1:0] is the vertex itself.
            degree = Q - 1
        require(degree >= Q-1, "unexpected deficiency on X=0")
        histogram[degree] += 1
    require(sum(histogram.values()) == 14576, "wrong total")
    require(sum(d*n for d, n in histogram.items()) % 2 == 0, "odd degree sum")
    return histogram, sorted(deficient)


def main():
    roots_i = [x for x in FIELD if SQ[x] == P-1]
    roots_v = [x for x in FIELD if SQ[SQ[x]] == 2]
    require(len(roots_i) == 2 and len(roots_v) == 4, "root count")
    half = INV[2]
    for i in roots_i:
        for v in roots_v:
            # Deliberately apply the generic rule outside its stated range.
            r = TIMES[PLUS[1][i]][INV[SQ[v]]]
            u = TIMES[i][SQ[v]]
            values = {0, PLUS[half][u], PLUS[half][TIMES[P-1][u]]}
            first = {s for s in FIELD if SQ[s] in values}
            excluded = {s for s in FIELD if SQ[s] in {half, 2, P-1}}
            require(first == {0, 3, 8, 5, 6}, "wrong generic first set")
            counts, low = census(survivors(r, first, D-excluded))
            require(low == [(1, 5, 119), (1, 6, 119)], "unexpected control")
            print(f"EXPECTED FAILURE generic i={i} v={v} r={r} "
                  f"delta={min(counts)} low=[1:1:5],[1:1:6]")
        # The characteristic-11 rule depends on i alone.
        r = TIMES[3][i]
        first = {2, 9, 4, 7}
        excluded = {0} | {TIMES[x][i] for x in (2, 9, 5, 6)}
        counts, low = census(survivors(r, first, D-excluded))
        require(not low and min(counts) == 120, "special rule failed")
        # Reference counts for q=121 in logs/degree_checks.csv, obtained
        # by the original deletion-based calculation in v0.1.2.
        require(counts == {120: 7880, 121: 6486, 122: 210},
                "degree distribution differs from the earlier calculation")
        print(f"PASS special i={i} r={r} N={sum(counts.values())} "
              f"delta={min(counts)} histogram={sorted(counts.items())}")
    print("PASS q=121 generic_controls=8 special_checks=2")


if __name__ == "__main__":
    main()
