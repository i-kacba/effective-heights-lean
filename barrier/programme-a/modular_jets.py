"""Certify the generic marked rank on the lifted mod-23 conic branch."""

from functools import reduce

from modular_witness import check

P = 23


def add(a,b):
    return [(x+y)%P for x,y in zip(a,b)]


def scale(a,s):
    return [s*x%P for x in a]


def mul(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1))%P for j in range(len(a))]


def cube(a):
    return mul(mul(a,a),a)


def inverse(a):
    coefficients = [pow(a[0],-1,P)]
    for j in range(1,len(a)):
        value = sum(a[i]*coefficients[j-i] for i in range(1,j+1))
        coefficients.append(-value*coefficients[0]%P)
    return coefficients


def derivative(a):
    return [(j*a[j])%P for j in range(1,len(a))]+[0]


def roots(x,y,values):
    n = len(x[0])
    g = []
    for r in range(3):
        row = []
        for c in range(3):
            target = add(add(x[(r+c)%3],y[(r-c)%3]),[1]+[0]*(n-1))
            series = [values[r][c]]+[0]*(n-1)
            unit = pow(3*series[0]**2,-1,P)
            for j in range(1,n):
                series[j] = (target[j]-cube(series[:j+1])[j])*unit%P
            row.append(series)
        g.append(row)
    return g


def conics(g):
    rows = []
    for r in range(3):
        i,j = (r+1)%3,(r+2)%3
        a,b,c = (mul(g[i][k],g[j][k]) for k in (i,j,r))
        rows.append(add(mul(c,add(a,b)),scale(add(add(mul(a,a),mul(a,b)),mul(b,b)),-1)))
    return rows


def echelon(rows,pivots):
    rows = [r[:] for r in rows]
    last = 0
    for j in range(pivots):
        i = next((i for i in range(last,len(rows)) if rows[i][j]%P),None)
        if i is None:
            continue
        rows[last],rows[i] = rows[i],rows[last]
        rows[last] = scale(rows[last],pow(rows[last][j],-1,P))
        for k,r in enumerate(rows):
            if k!=last:
                rows[k] = add(r,scale(rows[last],-r[j]))
        last += 1
    return last,rows


def determinant(matrix):
    if len(matrix)==1:
        return matrix[0][0]
    return sum((-1)**i*row[0]*determinant([other[1:] for j,other in enumerate(matrix) if j!=i])
               for i,row in enumerate(matrix))%P


def mark_differentials(g):
    marks = []
    for r in range(3):
        i,j = (r+1)%3,(r+2)%3
        for c in range(3):
            k,l = (c+1)%3,(c+2)%3
            xy = scale(reduce(mul,(g[i][k],g[i][l],g[j][k],g[j][l])),4)
            A,B,C = (cube(mul(g[i][s],g[j][s])) for s in (c,k,l))
            yy = scale(add(A,scale(add(B,C),-1)),4)
            marks.append((xy,yy))
    discriminants = [add(mul(y,y),scale(cube(x),-1)) for x,y in marks]
    assert all(D==discriminants[0] for D in discriminants)
    D = discriminants[0]
    half_dlog = scale(mul(derivative(D),inverse(D)),pow(2,-1,P))
    return [mul(add(derivative(y),scale(mul(y,half_dlog),-1)),inverse(scale(mul(x,x),3)))[:-1]
            for x,y in marks]


if __name__ == "__main__":
    precision = 10
    parameters = [8,14,10,5]
    values, J, columns, minor = check(P,parameters,{n**3%P:n for n in range(P)})
    assert columns==(0,1,2) and minor==16
    coefficients = [[value]+[0]*precision for value in parameters]
    coefficients[-1][1] = 1
    zero = [0]*(precision+1)
    for n in range(1,precision+1):
        x,y = [zero]+coefficients[:2], [zero]+coefficients[2:]
        residual = [r[n] for r in conics(roots(x,y,values))]
        rank, system = echelon([row[:3]+[-residual[i]] for i,row in enumerate(J)],3)
        assert rank==3
        for i in range(3):
            coefficients[i][n] = system[i][-1]
    x,y = [zero]+coefficients[:2], [zero]+coefficients[2:]
    g = roots(x,y,values)
    assert not any(v for r in conics(g) for v in r)
    forms = mark_differentials(g)
    for r in range(3):
        a,b,c = (forms[3*r+k] for k in ((r+1)%3,(r+2)%3,r))
        assert not any(add(add(a,b),scale(c,-1)))
    rank,_ = echelon([list(row) for row in zip(*forms)],9)
    assert rank==6
    print("relative precision",precision,"prime",P,"rank of invariant differential jets",rank)
    minor_cols = (1,2,3,5,6,7)
    minor = determinant([[forms[j][i] for j in minor_cols] for i in range(6)])
    assert minor==1
    print("minor in orders 0-5 and zero-based columns",minor_cols,":",minor)
    for row in zip(*forms):
        print(row)
