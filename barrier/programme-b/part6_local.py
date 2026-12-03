"""Finite congruence cuts on six labels, checked by two independent enumerations."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import isqrt, prod


def partitions(prefix=(0,)):
    if len(prefix) == 6:
        yield prefix
        return
    for label in range(max(prefix) + 2):
        yield from partitions(prefix + (label,))


def cut(labels):
    rows, cols = labels[:3], labels[3:]
    cells = [[int(r == c) for c in cols] for r in rows]
    arms = [sum(cells[i]) + sum(row[j] for row in cells) - 2 * cells[i][j]
            for i, j in product(range(3), repeat=2)]
    coeff = [cells[j][k] + cells[k][j] for j, k in combinations(range(3), 2)]
    readings = []
    for u, v in combinations(rows, 2):
        readings.append([len({u, v, z}) == 2 for z in cols])
    return (max(arms) - 2*min(coeff), sum(map(sum, readings)),
            sum(all(packet) for packet in readings))


def edge_check():
    # Start with all simple graphs. A valid equality graph is a union of cliques.
    # Encode the three-read tests directly by the number of edges in a triangle.
    pairs = list(combinations(range(6), 2))
    result = {}
    for bits in range(1 << len(pairs)):
        adj = [[False]*6 for _ in range(6)]
        for i, (a, b) in enumerate(pairs):
            adj[a][b] = adj[b][a] = bool(bits & (1 << i))
        if any(adj[a][b] + adj[a][c] + adj[b][c] == 2
               for a, b, c in combinations(range(6), 3)):
            continue
        arms = [sum(adj[a][l] for l in range(3, 6) if l != b)
                + sum(adj[l][b] for l in range(3) if l != a)
                for a in range(3) for b in range(3, 6)]
        pairsums = [sum(adj[a][b+3] for a in range(3) for b in range(3)
                        if a != b and a != c and b != c) for c in range(3)]
        counts = [sum(adj[a][b]+adj[b][z]+adj[z][a] == 1 for z in range(3, 6))
                  for a, b in combinations(range(3), 2)]
        result[bits] = (max(arms)-2*min(pairsums), sum(counts), counts.count(3))
    return result


def cut_certificate():
    reference = edge_check()
    actual = {}
    blind = set()
    individual, common = Fraction(0), Fraction(0)
    for labels in partitions():
        bits = sum(1 << i for i,(a,b) in enumerate(combinations(range(6), 2))
                   if labels[a] == labels[b])
        twice, total, full = actual[bits] = cut(labels)
        assert 0 <= twice <= 4
        if twice == 0:
            continue
        assert total
        individual = max(individual, Fraction(twice, 2*total))
        if full:
            common = max(common, Fraction(twice, 2*full))
        else:
            shape = sorted((labels[:3].count(x), labels[3:].count(x))
                           for x in set(labels))
            blind.add(tuple(shape))
    assert actual == reference and len(actual) == 203
    assert (individual, common) == (Fraction(1, 4), Fraction(3, 2))
    expected = """
    01.01.10.10.11 01.01.10.21 01.01.31 01.10.10.12
    01.10.11.11 01.10.22 01.11.21 01.32
    02.10.10.11 02.10.21 02.31 11.11.11
    """.split()
    assert {".".join(f"{r}{c}" for r,c in s) for s in blind} == set(expected)
    print("cuts", len(actual), "maximum K / individual hits", individual,
          "maximum K / complete packets on visible cuts", common)
    for shape in sorted(blind):
        print("blind", " ".join(f"{r}{c}" for r,c in shape))


def valuation(a, p):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def grid(rows, cols):
    s1 = sum(rows)-sum(cols)
    s2 = sum(a*b for a,b in combinations(rows, 2))-sum(a*b for a,b in combinations(cols, 2))
    delta = s2*s2 - 4*s1*(prod(rows)-prod(cols))
    cells = [[a-b for b in cols] for a in rows]
    assert len(set(sum(cells, []))) == 9
    marks = []
    for i, j in product(range(3), repeat=2):
        a, b = [cells[i][l] for l in range(3) if l != j]
        c, d = [cells[l][j] for l in range(3) if l != i]
        y = 4*(a*b+c*d-s1*cells[i][j])
        x3 = 64*a*b*c*d
        assert y*y == x3+16*delta
        marks.append((x3,y))
    assert marks[4] == marks[8]
    assert all(v+w != 0 for (_,v),(_,w) in combinations_with_replacement(marks, 2))
    return cells, marks, s2, delta


def lambda_11(digits):
    # 4-division polynomial evaluated on x^3 = C, y = 96*lambda.
    C = -10752
    def poly(lam):
        B = (96*lam)**2-C
        return C*C+20*B*C-8*B*B
    lam, modulus = 2, 11
    for _ in range(1, digits):
        choices = [lam+i*modulus for i in range(11)
                   if poly(lam+i*modulus) % (11*modulus) == 0]
        assert len(choices) == 1
        lam, modulus = choices[0], 11*modulus
    return lam


def axial_parameter_difference(r, lam, modulus):
    """Evaluate t_FG(4 Z01) - t_FG(Z00) without dividing by a nonunit."""
    u = r**3
    t, k = u*u, 1+lam*u
    _, points, _, _ = grid((t,k*(t-4),k*(t-3)), (0,3,4))
    cube_inverse = pow(3,-1,(modulus//11)*10)
    X = pow(points[1][0]//t, cube_inverse, modulus)
    Y = (points[1][1]//u) % modulus
    slope = (3*X**2*pow(2*Y,-1,modulus)) % modulus
    X2 = (slope*slope-2*X) % modulus
    Y2 = (slope*(X-X2)-Y) % modulus
    num = (9*X2**4-8*X2*Y2**2) % modulus
    den = (3*X2**2*(4*X2*Y2**2-num)-8*Y2**4) % modulus
    four_param = -2*Y2*num*pow(den,-1,modulus)
    raw_x = pow(points[0][0],cube_inverse,modulus)
    corner_param = -r*raw_x*pow(points[0][1],-1,modulus)
    return (four_param-corner_param) % modulus


def difference_parameter(points, i, j, u, modulus):
    """Formal parameter of Z_i-Z_j via the inverse chord slope."""
    roots = [pow(points[a][0]//u**2,pow(3,-1,(modulus//11)*10),modulus)
             for a in (i,j)]
    x, z = roots
    y, w = [points[a][1]//u for a in (i,j)]
    inv_slope = (y-w)*pow(x*x+x*z+z*z,-1,modulus) % modulus
    h = inv_slope
    return h*(1-(x+z)*h*h)*pow(1-(2*x+z)*h*h+y*h**3,-1,modulus) % modulus


def axial_lifts():
    for n in (1, 2, 5, 8):
        r, lam, modulus = 11**n, 2, 11
        assert axial_parameter_difference(r,lam,modulus) == 0
        for _ in range(4*n+3):
            choices = [lam+i*modulus for i in range(11)
                       if axial_parameter_difference(r,lam+i*modulus,11*modulus) == 0]
            assert len(choices) == 1
            lam, modulus = choices[0], 11*modulus
        # A perturbation in the last solved digit must destroy the equality.
        assert axial_parameter_difference(r,lam+modulus//11,modulus) != 0
        assert valuation(lam-lambda_11(4*n+4),11) == n
        u, t, k = r**3, r**6, 1+lam*r**3
        _, pts, _, _ = grid((t,k*(t-4),k*(t-3)),(0,3,4))
        assert pts[3][1]-pts[6][1] == -k*(pts[1][1]-pts[2][1])
        a = difference_parameter(pts,1,2,u,u*u)
        b = difference_parameter(pts,3,6,u,u*u)
        assert valuation(a,11) == valuation(b,11) == 3*n
        assert (a+b) % (u*u) == 0


def chord_controls():
    # Equal-sum pairs on both real forms, over Q. Compare Cayley products
    # projectively by [y1+y2 : y1*y2+B], without a square root of B.
    for B, point in [(-2,(3,5)),(108,(6,18))]:
        x,y = map(Fraction,point)
        points = [(x,y)]
        for i in range(1,10):
            X,Y = points[-1]
            slope = 3*x*x/(2*y) if i == 1 else (Y-y)/(X-x)
            xx = slope*slope-X-x
            yy = slope*(x-xx)-y
            assert yy*yy == xx**3+B
            points.append((xx,yy))
        for total in range(4,12):
            pairs = [(points[i-1][1],points[total-i-1][1]) for i in range(1,total//2+1)]
            products = [(u+v,u*v+B) for u,v in pairs]
            assert all(a*d != c*b for (a,b),(c,d) in combinations(products,2))
    for N in (4, 12, 72):
        linear = [[N*(3*i+j+1)+int(i == j == 0) for j in range(3)] for i in range(3)]
        assert linear[1][1]+linear[2][2] == linear[1][2]+linear[2][1]
        tor = [[i*j % 3 for j in range(3)] for i in range(3)]
        assert all((tor[i][j]+tor[k][l]-tor[i][l]-tor[k][j]) % 3 != 0
                   for i,k in combinations(range(3),2) for j,l in combinations(range(3),2))
        heights = [[N*2**(3*i+j)+int(i == j == 0) for j in range(3)] for i in range(3)]
        flat = sum(heights, [])
        assert len({a+b for a,b in combinations_with_replacement(flat,2)}) == 45
        assert max(max(row)-min(row) for row in heights) == 192*N
        assert max(max(col)-min(col) for col in zip(*heights)) == 252*N
    assert 8*7*26 == 1456 and 128*7*26*33 == 768768
    assert (499**2-400)**7 > 10**37


def gap_chord_control():
    # The first archived eight-cube completion has rational marks in the
    # upper left 2 by 2 block. The ninth value suffices for the axis data.
    roots = ((72,165,618),(115,178,619),(51,162,None))
    values = [[x**3 if x is not None else 235788435 for x in row] for row in roots]
    s1 = sum(values[i][i] for i in range(3))
    g = values[0][1]-values[0][0]
    assert all(row[1]-row[0] == g for row in values)
    for i in (0,1):
        pair = []
        for j in (0,1):
            a,b = [roots[i][k] for k in range(3) if k != j]
            c,d = [roots[k][j] for k in range(3) if k != i]
            pair.append((4*a*b*c*d,4*((a*b)**3+(c*d)**3-s1*values[i][j])))
        (x,y),(xx,yy) = pair
        B = y*y-x**3
        assert B and yy*yy-xx**3 == B
        m = Fraction(x*x+x*xx+xx*xx,y-yy)
        xd, intercept = m*m-x-xx, y-m*x
        yd = m*(x-xd)-y
        assert xd and yd*yd == xd**3+B
        # [a:b] represents the Cayley value (a+b*sqrt(B))/(a-b*sqrt(B)).
        a,b = yd,1
        for _ in range(3):
            a,b = a*intercept+B*b, a+b*intercept
        assert (y*yy-B)*b == (yy-y)*a
        assert (a*a-B*b*b)/(B*b*b) == (
            Fraction(g**4,B)*prod(Fraction(4*row[0]*row[1],g*g) for row in values))


def local_examples():
    cells, marks, _, delta = grid((1,216,64), (0,-7,-26))
    assert delta == 176459140 and min(sum(cells, [])) == 1
    assert min(abs(y+z) for (_,y),(_,z) in combinations_with_replacement(marks,2)) == 4*68
    for n in (1, 2, 5, 8):
        for p, branch in ((5,"low"),(5,"miss"),(5,"full"),(11,"order4")):
            u, t = p**(3*n), p**(6*n)
            if branch == "order4":
                k = 1+lambda_11(3*n)*u
            else:
                k = {"low": 6, "miss": 1+2*u, "full": 1+5*t}[branch]
            rows, cols = (t,k*(t-4),k*(t-3)), (0,3,4)
            cells, marks, s2, delta = grid(rows, cols)
            assert [valuation(x,p) for x in sum(cells, [])] == [6*n]+[0]*8
            assert all(valuation(a-b,p) == 0 for axis in (rows, cols) for a,b in combinations(axis,2))
            vd = valuation(delta,p)
            sig = vd//6
            pole = [max(0,6*sig-valuation(x3,p))//6 for x3,_ in marks]
            assert pole == [sig,0,0,0,sig,sig,0,sig,sig]
            for pi in permutations(range(3)):
                coeff = [cells[j][pi[l]]*cells[l][pi[j]] for j,l in combinations(range(3),2)]
                a,b,c = coeff
                assert (a-b-c)**2-4*b*c == delta
                assert min(valuation(x,p) for x in coeff) == 0
                assert max(pole[3*i+pi[i]] for i in range(3))-min(pole) == sig
            assert vd == (2 if branch == "low" else 6*n)
            w = valuation(s2,p)
            credit = min(n,max(w-3*n,0)) if vd == 6*n else 0
            assert credit == (n if branch == "full" else 0)
            if branch == "order4":
                B = 16*(delta//t)
                for idx in (1,2,3,6):
                    x3, y = marks[idx]
                    assert x3 % t == y % u == 0
                    X3, Y = x3//t, y//u
                    assert (X3+10752) % u == 0 and Y % 11 != 0
                    assert (X3**2+20*B*X3-8*B*B) % u == 0
                    # Independent tangent calculation in the smooth ring mod u.
                    # If 2P=(X',0), then (3X^2)(X-X')-2Y^2=0.
                    assert (36*X3*Y**2-27*X3**2-8*Y**4) % u == 0
    assert isqrt(4*500000**2//3) == 577350
    assert Fraction(5830)+(Fraction(34235,1000)+1080*29)/Fraction(74,1000) < 500000
    assert Fraction(2160*1000,74) < 500000
    assert Fraction(27,10)**29 > 4*Fraction(4,3)*500000**2
    assert Fraction(27,10)**14 > Fraction(6,5)*500000
    assert Fraction(27,10)**18 > 112*500000
    assert 6090+(Fraction(48395,1000)+1080*29+120*14+180*18)/Fraction(74,1000) < 500000
    assert Fraction((2160+120+180)*1000,74) < 500000
    assert 70+60*1800+(Fraction(20075,1000)+Fraction(159,10)*1800)/Fraction(74,1000) < 500000
    assert 339*4096 == 1388544
    print("16 local profiles, four-division, ratio and basis constants verified")


if __name__ == "__main__":
    cut_certificate()
    local_examples()
    axial_lifts()
    chord_controls()
    gap_chord_control()
    print("axial lifts, cross-axis cancellation, both chord signs and archived three-reading identity verified")
