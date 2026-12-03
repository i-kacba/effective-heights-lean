#!/usr/bin/env python3
"""Numerics for the symmetric-differential/mark-relation degree comparison."""

from fractions import Fraction as Q


def main():
    m=66
    H2=64
    K2=576
    c2=768
    nodes=256
    chi=(2*(K2-c2)*m**3-6*c2*m*m-(K2+3*c2)*m+K2+c2)//12
    assert m%3==0
    local=Q(4,27)*m**3+Q(4,9)*m*m+Q(1,3)*m
    lower=chi+nodes*local
    restriction=sum(max(0,320*j-H2*m+1) for j in range(m+1))
    print(f"order {m}, Euler {chi}, node correction {nodes*local}")
    print(f"global lower {lower}, restriction upper {restriction}, difference {lower-restriction}")
    assert lower>restriction
    for marks,sqrt_steps,branch_lines in ((6,2,11),(8,4,13)):
        cover_degree=256*2**sqrt_steps
        bound=m*Q(branch_lines-6,2)*cover_degree
        print(f"{marks} marks: common cover degree {cover_degree}, "
              f"plane degree at most {bound}, root degree at most {128*bound}, "
              f"exceptional fibre bound multiplier {cover_degree//2}")


if __name__=="__main__":
    main()
