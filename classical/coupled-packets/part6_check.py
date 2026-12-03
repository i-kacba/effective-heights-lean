"""Compare the C++ local and real screens against direct Python replays."""
from argparse import ArgumentParser
from ast import literal_eval

from part4_boundary import PACKETS, cubic_lift, dot, inspect, slopes, transverse_packets
from part5_filter import torsion_local
from real_log_screen import feasible
from torsion_real import check


def rows(path):
    with open(path) as stream:
        for line in stream:
            if line.startswith("("):
                yield literal_eval(line)


def ordinary_small_two_cubic(board, p):
    modes, _ = inspect(board, p, flex=True)
    if any(mode != "small-2" for mode in modes):
        return True
    if not modes:
        return False
    tests = transverse_packets(board, p)
    for r in ((0, 1), (1, 0), (1, 1)):
        images = [dot(v, r) % 2 for v in board]
        if any(sum(images[i] for i in line) % 2 for line in PACKETS):
            continue
        centres = [(-1, 0) if a else None for a in images]
        if cubic_lift(board, centres, p):
            continue
        for s in slopes(p):
            lead = [dot(v, s) % p for v in board]
            if any(dot(w, r) % 2 == 0 and
                   (images[i] or (dot(w, s) % p == 0 and lead[i])) for w, i in tests):
                continue
            for line in PACKETS:
                finite = [i for i in line if images[i]]
                total = sum(lead[i] for i in finite) if finite else sum(lead[i]**3 for i in line)
                if total % p:
                    break
            else:
                return True
    return False


def main():
    parser = ArgumentParser()
    parser.add_argument("m", type=int)
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("primes", type=int, nargs="*")
    parser.add_argument("--real", action="store_true")
    parser.add_argument("--small-two-cubic", action="store_true")
    args = parser.parse_args()
    emitted = set(rows(args.output))
    count = passed = 0
    for board in rows(args.input):
        count += 1
        if args.m == 1:
            if args.small_two_cubic:
                keep = all(ordinary_small_two_cubic(board, p) for p in args.primes)
            else:
                keep = all(inspect(board, p, flex=True)[0] for p in args.primes)
            if keep and args.real:
                keep = feasible(board)
        else:
            keep = all(torsion_local(board, args.m, p) for p in args.primes)
            if keep and args.real:
                keep = check(board, args.m)
        assert bool(keep) == (board in emitted), (board, keep)
        passed += bool(keep)
    assert passed == len(emitted)
    print(f"{count} direct checks, {passed} passes")


if __name__ == "__main__":
    main()
