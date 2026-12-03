"""Join first-failure witnesses for a single Part III determinant block."""
import argparse
from ast import literal_eval
from collections import Counter


def split_record(row):
    end = row.index("))") + 2
    return row[:end], row[end:].strip()


def records(path):
    if path:
        with open(path) as stream:
            for row in stream:
                if row.startswith("("):
                    yield split_record(row)


def refinement(path):
    if path:
        with open(path) as stream:
            for expected, line in enumerate(stream):
                index, _, data = line.strip().partition(" ")
                assert int(index) == expected
                yield "nonflex-three:" + data.split()[-1] if data.startswith("rejected ") else ""


def source(path, d):
    with open(path, "rb") as stream:
        start = 0
        for line in iter(stream.readline, b""):
            if line.startswith(b"delta "):
                if int(line.split()[1]) == d:
                    stream.seek(start)
                    for row in stream:
                        if row.startswith(b"delta "):
                            return
                        yield split_record(row.decode())
                start = stream.tell()
    raise ValueError(f"no determinant {d} block")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("delta", type=int)
    parser.add_argument("first_local", help="local_screen --ledger output")
    parser.add_argument("--cayley")
    parser.add_argument("--refine")
    parser.add_argument("--stage", nargs=2, metavar=("NAME", "FILE"),
                        action="append", default=[])
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    cayley = {}
    for raw, data in records(args.cayley):
        board = set(literal_eval(raw))
        if not any((-u, -v) in board for u, v in board):
            cayley[raw] = data
    additional = {}
    for kind, path in args.stage:
        for raw, data in records(path):
            assert raw not in additional or additional[raw].startswith("open ")
            if data.startswith("excluded:"):
                data = kind + ":" + data.removeprefix("excluded:")
            additional[raw] = data
    refine_log = refinement(args.refine)
    # Index breaks across different orders of real survivors in replay.
    after_cayley = {}
    early = args.delta == 10
    if not early:
        for raw, value in cayley.items():
            if value.startswith("undecided"):
                after_cayley[raw] = next(refine_log)
    counts = Counter()
    seen_cayley, seen_additional = set(), set()
    for raw, stage in source(args.first_local, args.delta):
        if stage == "pass":
            stage = next(refine_log) if early else ""
            if not stage:
                if raw not in cayley:
                    stage = "real"
                else:
                    seen_cayley.add(raw)
                    stage = cayley[raw]
                    if stage.startswith("undecided"):
                        stage = after_cayley[raw] if not early else ""
                        if not stage:
                            if raw in additional:
                                seen_additional.add(raw)
                                stage = additional[raw]
                            else:
                                stage = "open"
        counts[stage.split()[0]] += 1
        if args.emit:
            print(raw + "\t" + stage)
    assert next(refine_log, None) is None
    assert seen_cayley == set(cayley)
    assert seen_additional == set(additional)
    print("delta", args.delta, "total", sum(counts.values()), sorted(counts.items()))


if __name__ == "__main__":
    main()
