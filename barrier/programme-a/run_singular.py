"""Run one bounded Singular job and report the child process resource usage."""

import argparse
import resource
import subprocess
import sys
import time


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=argparse.FileType("r"))
    parser.add_argument("--singular", default="Singular")
    parser.add_argument("--seconds", type=int, default=7200)
    parser.add_argument("--address-space-mib", type=int, default=2900)
    args = parser.parse_args()
    size = args.address_space_mib*1024**2
    resource.setrlimit(resource.RLIMIT_CORE, (0,0))
    resource.setrlimit(resource.RLIMIT_AS, (size,size))
    start = time.monotonic()
    print(f"timeout {args.seconds} seconds, address-space limit {args.address_space_mib} MiB", flush=True)
    cmd = ["timeout", "-k", "5s", str(args.seconds), args.singular, "-q"]
    error = False
    with subprocess.Popen(cmd, stdin=args.input, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True) as process:
        for line in process.stdout:
            print(line, end="", flush=True)
            error |= line.lstrip().startswith("?")
        status = process.wait()
    peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    scale = 1024 if sys.platform == "darwin" else 1
    exit_status = status or int(error)
    print(f"exit {exit_status} elapsed {time.monotonic()-start:.3f} s peak RSS {peak//scale} KiB", flush=True)
    sys.exit(exit_status)
