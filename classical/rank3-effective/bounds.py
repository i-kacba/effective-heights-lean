"""Integer checks for the rank-three height and ramification budgets."""
from fractions import Fraction
from math import comb, factorial, isqrt


def main():
    embedding = 3**9 - 1
    ambient_degree = 3**9 * factorial(9)
    plane_entry = isqrt(4320**3)
    torus_degree = 6 * 3**3 * comb(9, 3) * 4320**3
    family_size = comb(9, 3) * plane_entry * (2 * plane_entry + 1)**18
    all_offsets = 3*6**6 + 3**6 - 3
    assert plane_entry == 283_939 and all_offsets == 140_694
    assert family_size * all_offsets * torus_degree < 10**132
    assert 270 + 5*(5*embedding + 20000) < 600000
    isolated = Fraction(ambient_degree * (620000 + 108) * torus_degree, 2)
    assert isolated < 2430*10**27

    degree, curve_height = 10**16, 10**22
    assert torus_degree < degree
    assert torus_degree * (216 + 2*(5*embedding + 20000)) < curve_height
    assert degree**3 + 16*degree**2 + 3*degree + 5 < 10**50
    sample_height = 10**24
    assert curve_height + degree*(4*10**6 + 20000) < sample_height
    field_degree = 10**35
    assert 288*degree**2 < field_degree
    primitive_height = 10**29
    assert (embedding + 75)*sample_height + 250 < primitive_height
    field_rd = 10**100
    assert field_degree + 2*(field_degree-1)*(field_degree+1)*primitive_height < field_rd
    plane_height = 10**76
    columns = (degree+1)*(3*degree+1)
    assert columns < 4*degree**2
    assert columns*(4*degree*10**25 + 120) < plane_height
    discriminant_height = 10**94
    assert 6*degree*(plane_height + 300) < discriminant_height
    assert curve_height + degree*(embedding*(10**95+5)+20000) < 10**116
    assert 2*degree*curve_height + 20000*degree**2 < 10**39

    omega_sum = 18*degree**3*(plane_height+8*degree)
    upsilon = 12*degree**2*plane_height
    cw = 400*omega_sum + 2*upsilon + 54*degree**3
    assert cw < 10**128
    assert 6*(field_rd+cw) < 10**129
    assert 60*(field_rd+cw) < 10**130

    weights = {2: 3*198, 3: 4*243}
    weights[6] = max(
        3*((198-n6)//3) + 4*((243-n6)//2) + min(5*n6, 9)
        for n6 in range(10)
    )
    assert weights == {2: 594, 3: 972, 6: 684}
    print('primitive Pluecker box:', plane_entry)
    print('threefold degree:', torus_degree)
    print('isolated log Z ceiling:', isolated)
    print('free-action log Z ceiling: 10^130')
    print('ramification weights:', weights)
    print('root degree above which all corresponding branched cases are effective:',
          {h: 10*b for h,b in weights.items()})


if __name__ == '__main__':
    main()
