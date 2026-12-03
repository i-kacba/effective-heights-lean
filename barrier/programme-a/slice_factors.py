"""Factor a finite slice's exact multiplication polynomial with python-flint."""

import argparse
from collections import Counter
import re

from flint import nmod_mat


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=argparse.FileType("r"))
    parser.add_argument("prime",type=int)
    args = parser.parse_args()
    content = args.file.read().split("MATRIX_BEGIN\n",1)[1].split("MATRIX_END\n",1)[0].strip()
    rows = [list(map(int,line.split(","))) for line in content.splitlines()
            if re.fullmatch(r"-?\d+(,-?\d+)*",line)]
    assert all(len(row)==len(rows) for row in rows)
    polynomial = nmod_mat(rows,args.prime).charpoly()
    factors = polynomial.factor()[1]
    counts = Counter((f.degree(),e) for f,e in factors)
    assert sum(degree*multiplicity*count for (degree,multiplicity),count in counts.items())==len(rows)
    print("characteristic",args.prime,"quotient dimension",len(rows))
    print("factor degree, multiplicity, number")
    for (degree,multiplicity),count in sorted(counts.items()):
        print(degree,multiplicity,count)
    print("squarefree",all(e==1 for f,e in factors))
