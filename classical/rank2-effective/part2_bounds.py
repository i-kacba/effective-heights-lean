"""Integer checks for the uniform cutoff and the finite list in PART2.md."""
from math import comb


def primitive_three_support(limit):
    mobius = [1] * (limit + 1)
    seen = [False] * (limit + 1)
    for p in range(2, limit + 1):
        if seen[p]:
            continue
        for k in range(p, limit + 1, p):
            seen[k] = True
            mobius[k] *= -1
        for k in range(p * p, limit + 1, p * p):
            mobius[k] = 0
    count = 0
    for k in range(1, limit + 1):
        m = limit // k
        count += mobius[k] * ((2*m+1)**3 - 1 - 6*m)
    assert count % 2 == 0
    return count // 2


def main():
    slope = 4320
    embedding = 3**9 - 1
    surface_degree = 18 * comb(9, 2) * slope**2
    directions = comb(9, 2) * slope * (2*slope+1)**14
    classes = 3**7 + 3*(2**7-1)
    class4 = 3*6**7 - 2*3**7
    class_minus27 = 3*3**7 - 2
    union = class4 + class_minus27 - 1
    assert (classes, class4, class_minus27, union) == (2568, 835434, 6559, 841992)
    assert directions * union * surface_degree < 10**77
    print('degree per surface:', surface_degree, 'upper indexed curve count:',
          directions * union * surface_degree)
    print('directions of support at most three excluded by the forest test:',
          comb(9, 2) + comb(9, 3)*primitive_three_support(slope))

    degree, curve_height = 10**11, 10**16
    assert surface_degree < degree
    assert (162 + 5*embedding + 20000)*surface_degree < curve_height
    assert degree**3 + 16*degree**2 + 3*degree + 5 < 10**34
    sample_height = 10**18
    assert curve_height + degree*(3*10**6 + 20000) < sample_height
    assert 288*degree**2 < 10**25
    primitive_height = 10**23
    assert (embedding + 75)*sample_height + 250 < primitive_height
    field_height = 10**74
    field_degree = 10**25
    assert field_degree + 2*(field_degree-1)*(field_degree+1)*primitive_height < field_height

    plane_height = 10**55
    columns = (degree+1)*(3*degree+1)
    assert columns < 4*degree**2
    assert columns*(4*degree*10**19 + 100) < plane_height
    discriminant_height = 10**68
    assert 6*degree*(plane_height + 300) < discriminant_height
    assert curve_height + degree*(embedding*(10**69+5)+20000) < 10**85
    assert 2*degree*curve_height + 20000*degree**2 < 10**28
    omega_sum = 18*degree**3*(plane_height+8*degree)
    upsilon = 12*degree**2*plane_height
    weil = 400*omega_sum + 2*upsilon + 54*degree**3
    assert weil < 10**93
    assert 6*(field_height+weil) < 10**94
    assert 60*(field_height+weil) < 10**95
    print('Chevalley–Weil bound:', weil)
    print('large-class ceiling for log Z: 10^95')


if __name__ == '__main__':
    main()
