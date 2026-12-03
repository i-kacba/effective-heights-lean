"""Compare the referee's footprints (part6_verify.out, FP lines) with the author's certificate transcript.

For every label and mode: the set of residue triples (cyclic indices of U, V, T) must be identical, and the
author's witness for each triple must be one of the tests that succeeded in the referee's own run.
Run from the repository root: python3 -B reviews/rank2-uniform/part6_compare.py
"""
from ast import literal_eval
from collections import Counter
from pathlib import Path

NAME = {'slope-two-or-origin': 'slope', 'slope-flex': 'slope', 'flex-coefficient': 'flexcoef',
        'flex-sum-depth': 'flexsum', 'translated-depth': 'translated', 'diagonal': 'diagonal',
        'torsion-centre': 'torsion', 'fractional-flex': 'fractional'}

mine = {}
for line in Path('reviews/rank2-uniform/part6_verify.out').read_text().splitlines():
    if line.startswith('FP '):
        parts = line.split()
        kind, row, mode, u, v, t = parts[1:7]
        tests = set(parts[7].split(',')) if len(parts) > 7 else set()
        mine[kind, int(row), mode, (int(u), int(v), int(t))] = tests

theirs = {}
for line in Path('classical/rank2-uniform/part6_certificates.txt').read_text().splitlines():
    kind, row, data = line.split(maxsplit=2)
    for mode, entries in literal_eval(data).items():
        for key, witness in entries:
            theirs[kind, int(row), mode, tuple(key)] = witness

only_mine = sorted(set(mine) - set(theirs))
only_theirs = sorted(set(theirs) - set(mine))
unsupported = [(k, w[0], sorted(mine[k])) for k, w in theirs.items() if k in mine and NAME[w[0]] not in mine[k]]
labels = {k[:2] for k in theirs}
print(f'labels {len(labels)}; referee footprints {len(mine)}, author footprints {len(theirs)}')
print(f'only referee {only_mine}; only author {only_theirs}')
print(f'author witnesses not among the referee\'s successful tests: {unsupported}')
print('author witness counts:', dict(sorted(Counter(w[0] for w in theirs.values()).items())))
flexsum = sorted({k[:2] for k, w in theirs.items() if w[0] == 'flex-sum-depth'})
print('labels with a flex-sum witness:', flexsum)
for k in sorted(k for k, w in theirs.items() if w[0] == 'flex-sum-depth'):
    print('  ', k, theirs[k], 'referee tests:', sorted(mine[k]))
