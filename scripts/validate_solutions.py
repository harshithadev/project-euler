#!/usr/bin/env python3
"""Validate solution coverage, source metadata, syntax, and computed answers."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import subprocess
import sys
import time
import warnings
from dataclasses import dataclass
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "manifest.json"
PYTHON_DIR = REPO_ROOT / "python"
ANSWER_PATTERN = re.compile(r"(?m)^Answer: (.+)$")

# Fast, deterministic coverage across the catalog plus every problem in the
# final batch. This stays practical on a fresh CI runner, including JIT startup.
CI_PROBLEMS = (
    "1,22,54,59,67,81,89,96,100,200,300,400,500,"
    "600,700,800,900,985-997"
)


@dataclass(frozen=True)
class RunResult:
    problem: int
    expected: str
    actual: str
    seconds: float
    returncode: int | None
    stderr: str
    timed_out: bool = False

    @property
    def passed(self) -> bool:
        return (
            not self.timed_out
            and self.returncode == 0
            and self.actual == self.expected
        )


def load_manifest() -> dict[str, dict]:
    return json.loads(MANIFEST_PATH.read_text())


def solution_path(problem: int) -> Path:
    return PYTHON_DIR / f"{problem:04d}.py"


def expected_answer(path: Path) -> str:
    match = ANSWER_PATTERN.search(path.read_text())
    if match is None:
        raise ValueError(f"{path.relative_to(REPO_ROOT)} has no Answer header")
    return match.group(1).strip()


def parse_problem_spec(spec: str, available: set[int]) -> list[int]:
    if spec == "ci":
        spec = CI_PROBLEMS
    if spec == "all":
        return sorted(available)

    selected: set[int] = set()
    for raw_part in spec.split(","):
        part = raw_part.strip()
        if not part:
            continue
        if "-" in part:
            start_text, end_text = part.split("-", 1)
            start = int(start_text)
            end = int(end_text)
            if start > end:
                raise ValueError(f"invalid descending range: {part}")
            selected.update(range(start, end + 1))
        else:
            selected.add(int(part))

    unknown = selected - available
    if unknown:
        raise ValueError(f"unknown problem IDs: {sorted(unknown)}")
    return sorted(selected)


def validate_structure(manifest: dict[str, dict], check_site: bool) -> list[str]:
    errors: list[str] = []
    ids = [int(problem) for problem in manifest]
    if ids != sorted(ids):
        errors.append("manifest entries are not numerically ordered")
    if ids and ids != list(range(1, ids[-1] + 1)):
        errors.append("manifest problem IDs are not contiguous from 1")

    files = {int(path.stem): path for path in PYTHON_DIR.glob("[0-9][0-9][0-9][0-9].py")}
    manifest_ids = set(ids)
    extra_files = set(files) - manifest_ids
    if extra_files:
        errors.append(f"Python files missing from manifest: {sorted(extra_files)}")

    warnings.simplefilter("error", SyntaxWarning)
    for problem in ids:
        entry = manifest[str(problem)]
        path = solution_path(problem)
        marked_solved = entry.get("solved", {}).get("python") is True

        if marked_solved and not path.is_file():
            errors.append(f"Problem {problem}: marked solved but {path.name} is missing")
            continue
        if path.is_file() and not marked_solved:
            errors.append(f"Problem {problem}: {path.name} exists but manifest says unsolved")
        if not path.is_file():
            continue

        source = path.read_text()
        required = (
            f"Project Euler Problem {problem}:",
            f"https://projecteuler.net/problem={problem}",
        )
        for text in required:
            if text not in source:
                errors.append(f"Problem {problem}: missing header text {text!r}")
        if ANSWER_PATTERN.search(source) is None:
            errors.append(f"Problem {problem}: missing Answer header")
        try:
            compile(source, str(path), "exec")
        except (SyntaxError, SyntaxWarning) as exc:
            errors.append(f"Problem {problem}: compile failed: {exc}")

    if check_site:
        dist = REPO_ROOT / "website" / "dist"
        pages = dist / "problems"
        if not (dist / "index.html").is_file():
            errors.append("website/dist/index.html is missing; run scripts/build_site.py")
        generated = set()
        if pages.is_dir():
            generated = {
                int(path.stem)
                for path in pages.glob("*.html")
                if path.stem.isdigit()
            }
        if generated != manifest_ids:
            missing = sorted(manifest_ids - generated)
            extra = sorted(generated - manifest_ids)
            errors.append(
                f"generated site page mismatch (missing={missing}, extra={extra})"
            )

    return errors


def run_solution(problem: int, timeout: float) -> RunResult:
    path = solution_path(problem)
    expected = expected_answer(path)
    started = time.perf_counter()
    try:
        completed = subprocess.run(
            [sys.executable, str(path)],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        return RunResult(
            problem=problem,
            expected=expected,
            actual="",
            seconds=time.perf_counter() - started,
            returncode=None,
            stderr=(exc.stderr or "")[-1000:],
            timed_out=True,
        )

    lines = [line.strip() for line in completed.stdout.splitlines() if line.strip()]
    return RunResult(
        problem=problem,
        expected=expected,
        actual=lines[-1] if lines else "",
        seconds=time.perf_counter() - started,
        returncode=completed.returncode,
        stderr=completed.stderr[-1000:],
    )


def run_selected(problems: list[int], jobs: int, timeout: float) -> list[RunResult]:
    results: list[RunResult] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as executor:
        futures = {
            executor.submit(run_solution, problem, timeout): problem
            for problem in problems
        }
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            results.append(result)
            status = "PASS" if result.passed else "FAIL"
            detail = result.actual if result.actual else "no output"
            if result.timed_out:
                detail = f"timeout after {timeout:g}s"
            print(
                f"{result.problem:04d} {status} {result.seconds:8.3f}s  {detail}",
                flush=True,
            )
    return sorted(results, key=lambda result: result.problem)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--run",
        metavar="SPEC",
        help="execute IDs/ranges (for example 1,22,985-997), 'ci', or 'all'",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=4,
        help="number of solution processes to run concurrently (default: 4)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=120,
        help="per-solution timeout in seconds (default: 120)",
    )
    parser.add_argument(
        "--check-site",
        action="store_true",
        help="also verify that website/dist contains every manifest page",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.jobs < 1:
        raise SystemExit("--jobs must be at least 1")
    if args.timeout <= 0:
        raise SystemExit("--timeout must be positive")

    manifest = load_manifest()
    errors = validate_structure(manifest, args.check_site)
    if errors:
        print("STRUCTURE CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    solved = {
        int(problem)
        for problem, entry in manifest.items()
        if entry.get("solved", {}).get("python") is True
    }
    print(
        f"STRUCTURE PASS: {len(manifest)} manifest entries, "
        f"{len(solved)} Python solutions"
    )

    if not args.run:
        return 0

    try:
        problems = parse_problem_spec(args.run, solved)
    except ValueError as exc:
        print(f"Invalid --run value: {exc}", file=sys.stderr)
        return 2

    results = run_selected(problems, args.jobs, args.timeout)
    failures = [result for result in results if not result.passed]
    if failures:
        print(f"ANSWER CHECK FAILED: {len(failures)} of {len(results)}")
        for result in failures:
            if result.stderr:
                print(f"{result.problem:04d} stderr: {result.stderr}")
        return 1

    elapsed = sum(result.seconds for result in results)
    print(
        f"ANSWER CHECK PASS: {len(results)} solutions "
        f"({elapsed:.3f}s aggregate process time)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
