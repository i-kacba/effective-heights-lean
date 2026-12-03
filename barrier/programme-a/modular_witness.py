"""Find a smooth modular witness for three compatible mixed-conic words."""

from itertools import combinations, product


def determinant(a, b, c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def check(p, parameters, cube_roots):
    x = (0, *parameters[:2])
    y = (0, *parameters[2:])
    g = [[cube_roots[(1+x[(r+c)%3]+y[(r-c)%3])%p] for c in range(3)] for r in range(3)]
    entries = {v for row in g for v in row}
    if 0 in entries or len(entries) != 9:
        return None

    jacobian = []
    for r in range(3):
        i, j = (r+1)%3, (r+2)%3
        columns = (i, j, r)
        a, b, c = (g[i][s]*g[j][s]%p for s in columns)
        D = ((a**3-b**3-c**3)**2-4*b**3*c**3)%p
        if not D or (c*(a+b)-a*a-a*b-b*b)%p:
            return None
        entry = [0]*4
        for s, weight in zip(columns, (c-2*a-b, c-a-2*b, a+b)):
            for u, v in ((i,j), (j,i)):
                diff = weight*g[v][s]*pow(3*g[u][s]**2,-1,p)
                xi, yi = (u+s)%3, (u-s)%3
                if xi:
                    entry[xi-1] += diff
                if yi:
                    entry[yi+1] += diff
        jacobian.append([d%p for d in entry])
    for columns in combinations(range(4), 3):
        minor = determinant(*(tuple(row[i] for i in columns) for row in jacobian))%p
        if minor:
            return g, jacobian, columns, minor
    return None


if __name__ == "__main__":
    for p in (11, 17, 23, 29, 41):
        cube_roots = {n**3%p:n for n in range(p)}
        for parameters in product(range(p), repeat=4):
            result = check(p, parameters, cube_roots)
            if result:
                print(p, parameters, *result)
                raise SystemExit(0)
    raise SystemExit("No smooth witness in the selected characteristics")
