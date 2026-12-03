"""Emit Singular input for the three-conic locus after projective cubing."""

import argparse

from intersection import distinctness_factors, emit_saturation


def polynomials(last_shift):
    X, Y = ("0", "x", "y"), ("0", "z", last_shift)
    values = [[f"(1+{X[(r+c)%3]}+{Y[(r-c)%3]})" for c in range(3)] for r in range(3)]
    products = []
    for r in range(3):
        s, u = (r+1)%3, (r+2)%3
        products.append(tuple(f"({values[s][j]}*{values[u][j]})" for j in (s,u,r)))
    equations = [f"(({a}+{b})*{c}-({a}-{b})^2)^3-27*{a}^2*{b}^2*{c}^2" for a,b,c in products]
    a,b,c = products[0]
    D = f"({a}-{b}-{c})^2-4*{b}*{c}"
    return equations, D, values


def emit(characteristic, decompose, include_repeats, last_shift, separating_form, smooth_slice,
         parameter, row_phase_vectors):
    equations, D, values = polynomials(last_shift)
    if decompose:
        print('LIB "primdec.lib";')
    else:
        print('LIB "elim.lib";')
    variables = "x,y,z,t" if last_shift=="t" and not parameter else "x,y,z"
    coefficients = f"({characteristic},t)" if parameter else str(characteristic)
    print(f"ring R={coefficients},({variables}),dp;")
    print(f"ideal I={','.join(equations)};")
    print('"starting first basis";')
    print('ideal J=slimgb(I); "dimension before saturation",dim(J),"basis size",size(J);')
    factors = sorted({v for row in values for v in row if v!="(1+0+0)"})+[f"({D})"]
    if not include_repeats:
        factors += distinctness_factors(("x","y","z",last_shift))
    if row_phase_vectors:
        factors += [f"(3+x+y+z+{last_shift})"]
    emit_saturation(factors)
    if smooth_slice:
        print('poly delta=det(jacob(I)); ideal smooth=slimgb(remove_closed(J,delta));')
        print('"smooth slice quotient length",vdim(smooth);')
    if separating_form:
        form = "+".join(f"({a})*{v}" for a,v in zip(separating_form,variables.split(",")))
        product = "*".join(variables.split(","))
        print('if(dim(J)==0){')
        print('  int d=vdim(J); ideal B=kbase(J); matrix M[d][d];')
        print(f'  poly fL={form}; for(int j=1;j<=d;j++){{M[1..d,j]=coeffs(reduce(fL*B[j],J),B,{product});}}')
        print('  "MATRIX_BEGIN";')
        print('  string line; int k; for(j=1;j<=d;j++){')
        print('    line=string(int(M[j,1])); for(k=2;k<=d;k++){line=line+","+string(int(M[j,k]));}')
        print('    line;')
        print('  }')
        print('  "MATRIX_END";')
        if row_phase_vectors:
            print('  "ROW_PHASE_VECTORS_BEGIN";')
            print("  matrix v;")
            for f in ("1", "1+x+z", f"(1+y+{last_shift})"):
                print(f'  v=coeffs(reduce({f},J),B,{product});')
                print('  line=string(int(v[1,1])); for(k=2;k<=d;k++){line=line+","+string(int(v[k,1]));}')
                print('  line;')
            print('  "ROW_PHASE_VECTORS_END";')
        print('}')
    if decompose:
        print('list P=minAssGTZ(J); "minimal primes",size(P);')
        print('for(int j=1;j<=size(P);j++){ideal K=P[j]; "prime",j,"dimension",dim(K); degree(K); K;}')
    print("quit;")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--characteristic", default=0, type=int)
    parser.add_argument("--decompose", action="store_true")
    parser.add_argument("--include-repeats", action="store_true")
    chart = parser.add_mutually_exclusive_group()
    chart.add_argument("--slice", type=int, help="fix the last additive shift to an integer")
    chart.add_argument("--parameter", action="store_true", help="use the last shift as a field parameter")
    parser.add_argument("--separating-form", type=int, nargs=3, metavar=("X", "Y", "Z"))
    parser.add_argument("--smooth-slice", action="store_true", help="count smooth geometric points of the slice")
    parser.add_argument("--row-phase-vectors", action="store_true",
                        help="also export root-lift radicands on the regular ordinate chart")
    args = parser.parse_args()
    if args.separating_form and (not args.characteristic or args.slice is None):
        parser.error("--separating-form requires a finite-field slice")
    if args.smooth_slice and args.slice is None:
        parser.error("--smooth-slice requires a slice")
    if args.row_phase_vectors and not args.separating_form:
        parser.error("--row-phase-vectors requires a separating form")
    last_shift = "t" if args.slice is None else f"({args.slice})"
    emit(args.characteristic, args.decompose, args.include_repeats, last_shift, args.separating_form,
         args.smooth_slice, args.parameter, args.row_phase_vectors)
