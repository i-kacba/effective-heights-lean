"""Compare the author's emitted strips with the referee's independent PARI enumeration.

Usage: python3 -B part4_compare.py AUTHOR_OUTPUT REFEREE_STRIPS [REFEREE_WORDS --exclude-124-and-N3]
  AUTHOR_OUTPUT : output of enumerate_rank_one.py --emit-strips (lines '((x1, x2, x3), (y1, y2, y3))')
  REFEREE_STRIPS: one '[x1, x2, x3, y1, y2, y3]' per line (part4_independent.gp)
With a words file (lines 'strip|word'), the referee set is first restricted to words with max index >= 4
and absolute word != (1,2,4): the set the degree sieve must keep.
"""
import ast
import sys


def author(path):
    out = set()
    for line in open(path):
        if line.startswith('(('):
            lo, hi = ast.literal_eval(line.strip())
            out.add(tuple(lo) + tuple(hi))
    return out


def referee(path):
    return {tuple(ast.literal_eval(line.strip())) for line in open(path) if line.strip()}


def referee_words(path):
    out = {}
    for line in open(path):
        if line.strip():
            s, w = line.strip().split('|')
            out[tuple(ast.literal_eval(s))] = tuple(sorted(map(abs, ast.literal_eval(w))))
    return out


def main():
    a = author(sys.argv[1])
    if len(sys.argv) > 3:
        words = referee_words(sys.argv[3])
        r = {s for s, w in words.items() if w[-1] >= 4 and w != (1, 2, 4)}
        print('referee strips with max index >= 4 and word != (1,2,4):', len(r), 'of', len(words))
    else:
        r = referee(sys.argv[2])
    print('author strips:', len(a), ' referee strips:', len(r))
    print('in author only:', len(a - r), ' in referee only:', len(r - a))
    for s in sorted(a ^ r)[:10]:
        print('  difference:', s, 'author' if s in a else 'referee')
    print('IDENTICAL' if a == r else 'DIFFERENT')


if __name__ == '__main__':
    main()
