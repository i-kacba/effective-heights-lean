"""Check the rank-one modules in their standalone import order."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import time

DIRECTORY = Path(__file__).resolve().parent
REPOSITORY = DIRECTORY.parents[1]
ELAN = Path.home() / ".elan/bin"
IMPORT = re.compile(r"^import (\w+)$", re.MULTILINE)


def import_order(entries):
    seen = set()

    def visit(name):
        if name in seen:
            return
        seen.add(name)
        source = DIRECTORY / f"{name}.lean"
        for dependency in IMPORT.findall(source.read_text()):
            if (DIRECTORY / f"{dependency}.lean").is_file():
                yield from visit(dependency)
        yield name

    for entry in entries:
        yield from visit(entry)


def wait_for_capacity():
    while True:
        memory = subprocess.check_output(["free", "-g"], text=True).splitlines()
        available = int(memory[1].split()[-1])
        running = subprocess.run(["pgrep", "-x", "lean"], stdout=subprocess.DEVNULL).returncode == 0
        if available >= 4 and os.getloadavg()[0] <= 24 and not running:
            return
        time.sleep(5)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", action="store_true", help="print the fixed import order")
    parser.add_argument("--cache", type=Path, default=DIRECTORY / ".lean-check/replay")
    parser.add_argument("modules", nargs="*", default=["HeightFloor", "PureWord123", "RankOne"])
    args = parser.parse_args()
    modules = list(import_order(args.modules))
    if args.plan:
        print("\n".join(modules))
        return

    cache = args.cache.resolve()
    cache.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    pinned_path = subprocess.check_output(
        [ELAN / "lake", "env", "printenv", "LEAN_PATH"], cwd=REPOSITORY, text=True
    ).strip()
    env["LEAN_PATH"] = os.pathsep.join((str(cache), pinned_path))
    for module in modules:
        wait_for_capacity()
        start = time.monotonic()
        command = ["nice", "-n", "19", ELAN / "lean", "-j1", "-o",
                   cache / f"{module}.olean", DIRECTORY / f"{module}.lean"]
        child = subprocess.Popen(command, cwd=REPOSITORY, env=env)
        _, status, usage = os.wait4(child.pid, 0)
        child.returncode = os.waitstatus_to_exitcode(status)
        print(f"{module} exit={child.returncode} elapsed={time.monotonic()-start:.2f} "
              f"maxrss_kib={usage.ru_maxrss}", flush=True)
        if child.returncode:
            raise SystemExit(child.returncode)


if __name__ == "__main__":
    main()
