#!/usr/bin/env python3
"""Validate adapted-solution attribution metadata and report provenance."""

from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
from urllib.parse import urlparse


REPO_ROOT = Path(__file__).resolve().parent.parent
SOLUTION_PATTERNS = {
    "Python": ("python", "[0-9][0-9][0-9][0-9].py"),
    "C++": ("cpp", "[0-9][0-9][0-9][0-9].cpp"),
    "Java": ("java", "Problem[0-9][0-9][0-9][0-9].java"),
}
ADAPTED_MARKER = "Algorithm adapted from"
ADAPTED_PATTERN = re.compile(
    r"(?m)^Algorithm adapted from (?P<label>[^:\n]+):\n"
    r"(?P<url>https://[^\s]+)$"
)


def source_family(url: str) -> str:
    host = urlparse(url).hostname
    if host == "eulersolve.org":
        return "EulerSolve"
    if host == "euler.stephan-brumme.com":
        return "Stephan Brumme"
    return host or "Unknown"


def validate() -> tuple[dict[str, Counter[str]], list[str]]:
    report: dict[str, Counter[str]] = {}
    errors: list[str] = []

    for language, (directory, pattern) in SOLUTION_PATTERNS.items():
        counts: Counter[str] = Counter()
        paths = sorted((REPO_ROOT / directory).glob(pattern))
        for path in paths:
            source = path.read_text()
            marker_count = source.count(ADAPTED_MARKER)
            matches = list(ADAPTED_PATTERN.finditer(source))

            if marker_count == 0:
                counts["No external adaptation marker"] += 1
                continue
            if marker_count != 1 or len(matches) != 1:
                errors.append(
                    f"{path.relative_to(REPO_ROOT)}: expected exactly one "
                    f"complete '{ADAPTED_MARKER}' notice"
                )
                continue

            match = matches[0]
            url = match.group("url")
            parsed = urlparse(url)
            if parsed.scheme != "https" or not parsed.hostname:
                errors.append(
                    f"{path.relative_to(REPO_ROOT)}: attribution URL must be "
                    "a direct HTTPS URL"
                )
                continue
            counts[source_family(url)] += 1

        report[language] = counts

    return report, errors


def main() -> int:
    report, errors = validate()
    if errors:
        print("PROVENANCE CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    families = sorted(
        {family for counts in report.values() for family in counts},
        key=lambda family: (family == "No external adaptation marker", family),
    )
    print("PROVENANCE PASS")
    print(f"{'Source family':34} {'Python':>8} {'C++':>8} {'Java':>8}")
    for family in families:
        values = [report[language][family] for language in SOLUTION_PATTERNS]
        print(
            f"{family:34} "
            + " ".join(f"{value:8d}" for value in values)
        )

    totals = [
        sum(report[language].values()) for language in SOLUTION_PATTERNS
    ]
    print(f"{'Total solution files':34} " + " ".join(f"{n:8d}" for n in totals))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
