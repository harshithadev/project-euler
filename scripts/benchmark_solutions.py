#!/usr/bin/env python3
"""Benchmark Project Euler solution entry points and verify their answers."""

from __future__ import annotations

import argparse
import concurrent.futures
from datetime import UTC, datetime
import json
import platform
from pathlib import Path
import sys

from validate_solutions import (
    CI_PROBLEMS,
    load_manifest,
    parse_problem_spec,
    run_solution,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "problems",
        nargs="?",
        default=CI_PROBLEMS,
        help="IDs/ranges, 'ci', or 'all' (default: CI benchmark set)",
    )
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--timeout", type=float, default=300)
    parser.add_argument(
        "--json",
        type=Path,
        metavar="PATH",
        help="optionally write machine-readable benchmark results",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.jobs < 1:
        raise SystemExit("--jobs must be at least 1")

    manifest = load_manifest()
    solved = {
        int(problem)
        for problem, entry in manifest.items()
        if entry.get("solved", {}).get("python") is True
    }
    try:
        problems = parse_problem_spec(args.problems, solved)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:
        results = list(
            executor.map(
                lambda problem: run_solution(problem, args.timeout),
                problems,
            )
        )

    print("| Problem | Status | Seconds | Answer |")
    print("|---:|:---:|---:|:---|")
    for result in sorted(results, key=lambda item: item.seconds, reverse=True):
        status = "pass" if result.passed else "FAIL"
        answer = result.actual or ("timeout" if result.timed_out else "no output")
        print(
            f"| {result.problem:04d} | {status} | "
            f"{result.seconds:.3f} | {answer} |"
        )

    if args.json:
        payload = {
            "generated_at": datetime.now(UTC).isoformat(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "jobs": args.jobs,
            "results": [
                {
                    "problem": result.problem,
                    "status": "pass" if result.passed else "fail",
                    "seconds": round(result.seconds, 6),
                    "expected": result.expected,
                    "actual": result.actual,
                    "timed_out": result.timed_out,
                }
                for result in results
            ],
        }
        args.json.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"Wrote {args.json}")

    return 0 if all(result.passed for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
