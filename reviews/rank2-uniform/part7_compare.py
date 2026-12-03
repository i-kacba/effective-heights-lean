"""Compare the referee's footprints at p = 5, 7 (part7_verify.out, FP lines) with the author's certificate.

For every pinned label: the set of residue footprints (mode, unit class, U, V) must be identical; every author
witness must be matched by one of the referee's independently coded tests (graph witnesses, Theorem 6, are not
recoded: the script reports which referee test covers those footprints); and the whole-prime conclusions are
listed: a label is excluded at p when every footprint at p is excluded by a referee test.
Run from the repository root: python3 -B reviews/rank2-uniform/part7_compare.py
"""
from ast import literal_eval
from collections import Counter, defaultdict
from pathlib import Path

NAME = {'slope-two': 'slope', 'slope-flex': 'slope', 'torsion-centre': 'torsion', 'translated': 'translated',
        'zero-sum': 'translated', 'flex-coefficients': 'flexcoef', 'flex-next': 'flexnext',
        'fractional-flex': 'fractional', 'diagonal': 'diagonal', 'nonunit-cycle': 'thm7'}


def pt(q):
    return 'O' if q is None else f'{q[0]},{q[1]}'


mine = {}
for line in Path('reviews/rank2-uniform/part7_verify.out').read_text().splitlines():
    if line.startswith('FP '):
        parts = line.split()
        name, p, mode, b, u, v = parts[1:7]
        mine[name, int(p), mode, int(b), u, v] = set(parts[7].split(',')) if len(parts) > 7 else set()

theirs = {}
for line in Path('classical/rank2-uniform/part7_certificates.txt').read_text().splitlines():
    name, p, raw = line.split(maxsplit=2)
    if int(p) not in (5, 7):
        continue
    for mode, b, u, v, w in literal_eval(raw):
        theirs[name, int(p), mode, b, pt(u), pt(v)] = w

print(f'footprints at 5 and 7: referee {len(mine)}, author {len(theirs)}')
print('only referee:', sorted(set(mine) - set(theirs)))
print('only author:', sorted(set(theirs) - set(mine)))
unmatched, graph = [], Counter()
for k, w in theirs.items():
    if w is None or k not in mine:
        continue
    if w[0] == 'graph':
        graph[tuple(sorted(mine[k]))] += 1
    elif NAME.get(w[0]) not in mine[k]:
        unmatched.append((k, w[0], sorted(mine[k])))
print('author witnesses not matched by a referee test:', unmatched)
print('graph-witness footprints, referee tests found there:', dict(graph))
retained = Counter((k[0], k[1], tuple(sorted(mine[k]))) for k, w in theirs.items() if w is None and k in mine)
print('author-retained footprints, by referee tests found there:')
for key, n in sorted(retained.items()):
    print('  ', key, n)
whole = defaultdict(lambda: [0, 0])
for k, tests in mine.items():
    whole[k[0], k[1]][0] += 1
    whole[k[0], k[1]][1] += not tests
print('labels excluded by referee tests at a whole prime:',
      sorted(f'{n}@{p}' for (n, p), (t, o) in whole.items() if o == 0))
print('labels with open footprints:', sorted(f'{n}@{p}:{o}/{t}' for (n, p), (t, o) in whole.items() if o))
