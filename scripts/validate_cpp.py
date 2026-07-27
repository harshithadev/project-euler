#!/usr/bin/env python3
"""Compile C++ solutions with strict warnings and verify their answers."""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from validate_solutions import (
    REPO_ROOT,
    expected_answer,
    load_manifest,
    parse_problem_spec,
)


CPP_DIR = REPO_ROOT / "cpp"


@dataclass(frozen=True)
class CppResult:
    problem: int
    passed: bool
    stage: str
    seconds: float
    expected: str
    actual: str
    detail: str


def cpp_path(problem: int) -> Path:
    return CPP_DIR / f"{problem:04d}.cpp"


def validate_structure(manifest: dict[str, dict]) -> tuple[set[int], list[str]]:
    errors: list[str] = []
    solved = {
        int(problem)
        for problem, entry in manifest.items()
        if entry.get("solved", {}).get("cpp") is True
    }
    files = {
        int(path.stem): path
        for path in CPP_DIR.glob("[0-9][0-9][0-9][0-9].cpp")
    }
    manifest_ids = {int(problem) for problem in manifest}

    for problem in sorted(solved - set(files)):
        errors.append(f"Problem {problem}: marked C++ solved but file is missing")
    for problem in sorted(set(files) - solved):
        if problem in manifest_ids:
            errors.append(f"Problem {problem}: C++ file exists but manifest says unsolved")
        else:
            errors.append(f"Problem {problem}: C++ file is missing from manifest")

    for problem in sorted(solved & set(files)):
        source = files[problem].read_text()
        required = (
            f"Project Euler Problem {problem}:",
            f"https://projecteuler.net/problem={problem}",
        )
        for text in required:
            if text not in source:
                errors.append(f"Problem {problem}: missing header text {text!r}")
        try:
            expected_answer(files[problem])
        except ValueError as exc:
            errors.append(str(exc))

    return solved, errors


def compile_and_run(
    problem: int,
    compiler: str,
    build_dir: Path,
    compile_timeout: float,
    run_timeout: float,
) -> CppResult:
    source = cpp_path(problem)
    executable = build_dir / f"{problem:04d}"
    expected = expected_answer(source)
    started = time.perf_counter()

    command = [
        compiler,
        "-std=c++20",
        "-O2",
        "-Wall",
        "-Wextra",
        "-Werror",
        "-pedantic",
        str(source),
        "-o",
        str(executable),
    ]
    try:
        compiled = subprocess.run(
            command,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=compile_timeout,
        )
    except subprocess.TimeoutExpired:
        return CppResult(
            problem, False, "compile", time.perf_counter() - started,
            expected, "", f"compile timeout after {compile_timeout:g}s"
        )
    if compiled.returncode != 0:
        return CppResult(
            problem, False, "compile", time.perf_counter() - started,
            expected, "", (compiled.stderr or compiled.stdout)[-2000:]
        )

    try:
        completed = subprocess.run(
            [str(executable)],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=run_timeout,
        )
    except subprocess.TimeoutExpired:
        return CppResult(
            problem, False, "run", time.perf_counter() - started,
            expected, "", f"run timeout after {run_timeout:g}s"
        )

    lines = [line.strip() for line in completed.stdout.splitlines() if line.strip()]
    actual = lines[-1] if lines else ""
    passed = completed.returncode == 0 and actual == expected
    detail = ""
    if not passed:
        detail = (
            f"expected={expected!r} actual={actual!r} "
            f"returncode={completed.returncode} stderr={completed.stderr[-1000:]!r}"
        )
    return CppResult(
        problem, passed, "run", time.perf_counter() - started,
        expected, actual, detail
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--problems",
        default="all",
        help="IDs/ranges or 'all' (default: all solved C++ problems)",
    )
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--compile-timeout", type=float, default=60)
    parser.add_argument("--run-timeout", type=float, default=30)
    parser.add_argument(
        "--compiler",
        default=os.environ.get("CXX", "c++"),
        help="C++ compiler command (default: CXX or c++)",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="validate manifest/file/header agreement without compiling",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.jobs < 1:
        raise SystemExit("--jobs must be at least 1")
    compiler = shutil.which(args.compiler)
    if compiler is None and not args.check_only:
        raise SystemExit(f"C++ compiler not found: {args.compiler}")

    solved, errors = validate_structure(load_manifest())
    if errors:
        print("C++ STRUCTURE CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"C++ STRUCTURE PASS: {len(solved)} solutions")
    if args.check_only:
        return 0

    try:
        selected = parse_problem_spec(args.problems, solved)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    with tempfile.TemporaryDirectory(prefix="project-euler-cpp-") as temporary:
        build_dir = Path(temporary)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:
            futures = {
                executor.submit(
                    compile_and_run,
                    problem,
                    compiler,
                    build_dir,
                    args.compile_timeout,
                    args.run_timeout,
                ): problem
                for problem in selected
            }
            results: list[CppResult] = []
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                results.append(result)
                status = "PASS" if result.passed else "FAIL"
                output = result.actual or result.detail.splitlines()[-1]
                print(
                    f"{result.problem:04d} {status} {result.seconds:7.3f}s  {output}",
                    flush=True,
                )

    failures = [result for result in results if not result.passed]
    if failures:
        print(f"C++ ANSWER CHECK FAILED: {len(failures)} of {len(results)}")
        for result in sorted(failures, key=lambda item: item.problem):
            print(f"{result.problem:04d} {result.stage}: {result.detail}")
        return 1

    print(f"C++ ANSWER CHECK PASS: {len(results)} solutions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
