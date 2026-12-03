"""Exact tangent tests at positive repeated Latin configurations."""
from itertools import combinations
from sympy import Integer, Matrix, diff, symbols

a,b,c = symbols("a b c")
T = a*a+a*b+b*b
SEEDS = {
    "mixed-conic": (T-c*(a+b), (3,6,7)),
    "identity-cubic": ((a-c)**2*(a+2*c)-b**3, (10,6,7)),
    "doubling-line": (a-b-c, (3,1,2)),
    "double-sum-conic": (T-c*c, (3,5,7)),
    "torsion-cubic": ((a-c)**2*(a+c)-b**3, (9,4,7)),
    "torsion-quartic": (T*T-(a+b)*c**3, (366183614348580,2232736001811420,2384717461277761)),
}

def index(row, col):
    return 3*row+col

def constraint_rows(values):
    rows = []
    for axis in (0,1):
        for j in (1,2):
            rows.append([3*x*x*int((i//3 if axis==0 else i%3)==j)
                         -3*x*x*int((i//3 if axis==0 else i%3)==0)
                         for i,x in enumerate(values)])
    return rows

def compare(values, i, j):
    return [int(k==i)-int(k==j) for k in range(len(values))]

def jacobian(f, shape):
    # g_ij = 1/shape[(i+j) mod 3]. Each packet is a permutation of shape,
    # scaled by the reciprocal product. Compute on this exact affine cone.
    val = [1/shape[(i+j)%3] for i in range(3) for j in range(3)]
    result = []
    for axis in (0,1):
        for k in range(3):
            factor_slots = [None]*3
            for j in range(3):
                i,l = [o for o in range(3) if o!=k]
                factor_slots[(k+j)%3] = (index(i,j),index(l,j)) if axis==0 else (index(j,i),index(j,l))
            packet = [val[i]*val[j] for i,j in factor_slots]
            f_value = f.subs(dict(zip((a,b,c),packet)))
            assert f_value == 0
            gradient = [0]*9
            for (i,j),name in zip(factor_slots,(a,b,c)):
                deriv = diff(f,name).subs(dict(zip((a,b,c),packet)))
                gradient[i] += deriv*val[j]
                gradient[j] += deriv*val[i]
            result.append(gradient)
    return val, result

def main():
    for name,(f,raw_shape) in SEEDS.items():
        shape = [Integer(x) for x in raw_shape]
        values, relations = jacobian(f,shape)
        base = constraint_rows(values)
        assert Matrix(base).rank()==4
        coincidences = [(i,j) for i,j in combinations(range(9),2) if values[i]==values[j]]
        for k in (2,3,4,6):
            digest = {}
            for subset in combinations(range(6),k):
                nrows = sum(i<3 for i in subset)
                kind = min(nrows,k-nrows)
                mat = Matrix(base+[relations[i] for i in subset])
                rank = mat.rank()
                forced = sum(mat.col_join(Matrix([compare(values,i,j)])).rank()==rank
                             for i,j in coincidences)
                label = (k,kind,8-rank,forced)
                digest[label] = digest.get(label,0)+1
            print(name, sorted(digest.items()))

if __name__ == "__main__":
    main()
