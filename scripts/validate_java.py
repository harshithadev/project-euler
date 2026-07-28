#!/usr/bin/env python3
"""Compile Java solutions with strict warnings and verify their answers."""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import re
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


JAVA_DIR = REPO_ROOT / "java"
CLASS_PATTERN = re.compile(r"(?m)^public (?:final )?class (Problem\d{4})\b")


@dataclass(frozen=True)
class JavaResult:
    problem: int
    passed: bool
    stage: str
    seconds: float
    expected: str
    actual: str
    detail: str


def java_path(problem: int) -> Path:
    return JAVA_DIR / f"Problem{problem:04d}.java"


def class_name(problem: int) -> str:
    return f"Problem{problem:04d}"


def resolve_tool(command: str, fallback_name: str) -> str | None:
    fallback = Path("/opt/homebrew/opt/openjdk@21/bin") / fallback_name
    if command == fallback_name and fallback.is_file():
        return str(fallback)
    resolved = shutil.which(command)
    if resolved is not None:
        return resolved
    return str(fallback) if fallback.is_file() else None


def validate_structure(manifest: dict[str, dict]) -> tuple[set[int], list[str]]:
    errors: list[str] = []
    solved = {
        int(problem)
        for problem, entry in manifest.items()
        if entry.get("solved", {}).get("java") is True
    }
    files = {
        int(path.stem.removeprefix("Problem")): path
        for path in JAVA_DIR.glob("Problem[0-9][0-9][0-9][0-9].java")
    }
    manifest_ids = {int(problem) for problem in manifest}

    for problem in sorted(solved - set(files)):
        errors.append(f"Problem {problem}: marked Java solved but file is missing")
    for problem in sorted(set(files) - solved):
        if problem in manifest_ids:
            errors.append(
                f"Problem {problem}: Java file exists but manifest says unsolved"
            )
        else:
            errors.append(f"Problem {problem}: Java file is missing from manifest")

    for problem in sorted(solved & set(files)):
        source = files[problem].read_text()
        required = (
            f"Project Euler Problem {problem}:",
            f"https://projecteuler.net/problem={problem}",
        )
        for text in required:
            if text not in source:
                errors.append(f"Problem {problem}: missing header text {text!r}")
        match = CLASS_PATTERN.search(source)
        expected_class = class_name(problem)
        if match is None or match.group(1) != expected_class:
            errors.append(
                f"Problem {problem}: expected public class {expected_class}"
            )
        try:
            expected_answer(files[problem])
        except ValueError as exc:
            errors.append(str(exc))

    return solved, errors


def compile_and_run(
    problem: int,
    javac: str,
    java: str,
    build_root: Path,
    compile_timeout: float,
    run_timeout: float,
) -> JavaResult:
    source = java_path(problem)
    output_dir = build_root / f"{problem:04d}"
    output_dir.mkdir()
    expected = expected_answer(source)
    started = time.perf_counter()

    compile_command = [
        javac,
        "--release",
        "21",
        "-encoding",
        "UTF-8",
        "-Xlint:all",
        "-Werror",
        "-d",
        str(output_dir),
        str(source),
    ]
    try:
        compiled = subprocess.run(
            compile_command,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=compile_timeout,
        )
    except subprocess.TimeoutExpired:
        return JavaResult(
            problem,
            False,
            "compile",
            time.perf_counter() - started,
            expected,
            "",
            f"compile timeout after {compile_timeout:g}s",
        )
    if compiled.returncode != 0:
        return JavaResult(
            problem,
            False,
            "compile",
            time.perf_counter() - started,
            expected,
            "",
            (compiled.stderr or compiled.stdout)[-3000:],
        )

    run_command = [
        java,
        "-ea",
        "-Xmx2g",
        "-cp",
        str(output_dir),
        class_name(problem),
    ]
    try:
        completed = subprocess.run(
            run_command,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=run_timeout,
        )
    except subprocess.TimeoutExpired:
        return JavaResult(
            problem,
            False,
            "run",
            time.perf_counter() - started,
            expected,
            "",
            f"run timeout after {run_timeout:g}s",
        )

    lines = [line.strip() for line in completed.stdout.splitlines() if line.strip()]
    actual = lines[-1] if lines else ""
    passed = completed.returncode == 0 and actual == expected
    detail = ""
    if not passed:
        detail = (
            f"expected={expected!r} actual={actual!r} "
            f"returncode={completed.returncode} stderr={completed.stderr[-1500:]!r}"
        )
    return JavaResult(
        problem,
        passed,
        "run",
        time.perf_counter() - started,
        expected,
        actual,
        detail,
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--problems",
        default="all",
        help="IDs/ranges or 'all' (default: all solved Java problems)",
    )
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--compile-timeout", type=float, default=60)
    parser.add_argument("--run-timeout", type=float, default=180)
    parser.add_argument(
        "--javac",
        default=os.environ.get("JAVAC", "javac"),
        help="Java compiler command (default: JAVAC or javac)",
    )
    parser.add_argument(
        "--java",
        default=os.environ.get("JAVA", "java"),
        help="Java runtime command (default: JAVA or java)",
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
    if args.compile_timeout <= 0 or args.run_timeout <= 0:
        raise SystemExit("timeouts must be positive")

    manifest = load_manifest()
    solved, errors = validate_structure(manifest)
    if errors:
        print("JAVA STRUCTURE CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"JAVA STRUCTURE PASS: {len(solved)} solutions")

    if args.check_only:
        return 0

    javac = resolve_tool(args.javac, "javac")
    java = resolve_tool(args.java, "java")
    if javac is None:
        print(f"Java compiler not found: {args.javac}")
        return 2
    if java is None:
        print(f"Java runtime not found: {args.java}")
        return 2

    try:
        problems = parse_problem_spec(args.problems, solved)
    except ValueError as exc:
        print(f"Invalid --problems value: {exc}")
        return 2

    with tempfile.TemporaryDirectory(prefix="project-euler-java-") as temp_dir:
        build_root = Path(temp_dir)
        results: list[JavaResult] = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:
            futures = {
                executor.submit(
                    compile_and_run,
                    problem,
                    javac,
                    java,
                    build_root,
                    args.compile_timeout,
                    args.run_timeout,
                ): problem
                for problem in problems
            }
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                results.append(result)
                status = "PASS" if result.passed else "FAIL"
                detail = result.actual if result.actual else result.detail.splitlines()[-1]
                print(
                    f"{result.problem:04d} {status} {result.seconds:8.3f}s  {detail}",
                    flush=True,
                )

    failures = [result for result in results if not result.passed]
    if failures:
        print(f"JAVA ANSWER CHECK FAILED: {len(failures)} of {len(results)}")
        for result in sorted(failures, key=lambda item: item.problem):
            print(f"{result.problem:04d} {result.stage}: {result.detail}")
        return 1

    print(f"JAVA ANSWER CHECK PASS: {len(results)} solutions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
