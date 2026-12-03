"""Referee completeness check of the Part V/VI free search at small determinant, all words.

Input: lines "key | board | rect" from part4_enum.cpp built with -DFULLWORD (independent
enumerator: no opposites, Prior packet constraints, short-word sign screen, words of any
size admitted without sign data). Keeps the orbits with no additive-rectangle equality that
pass the referee's own Part II inert screen (part2_local_check.py) at both 5 and 11, and
prints their keys. These should be exactly the keys of `part5_search D 1 --no-lift`.
Usage: python3 -B part6_census_check.py < full-D.txt > keys
"""
import sys
from ast import literal_eval

from part2_local_check import Field, basis_coords, passes

F5, F11 = Field(5), Field(11)
kept = total = 0
for line in sys.stdin:
    key, board, rect = (x.strip() for x in line.split("|"))
    total += 1
    if rect != "0":
        continue
    lab = basis_coords(literal_eval("[" + board.replace(")(", "),(") + "]"))
    if passes(lab, F5) and passes(lab, F11):
        kept += 1
        print(key)
sys.stderr.write(f"orbits {total}, kept after rectangle and Part II at 5 and 11: {kept}\n")
