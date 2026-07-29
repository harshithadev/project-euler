<div align="center">

# Project Euler Solutions

### Problems 1–997, implemented in Python, C++20, and Java 21

[![CI](https://github.com/harshithadev/project-euler/actions/workflows/ci.yml/badge.svg)](https://github.com/harshithadev/project-euler/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-997%2F997-5b8cff?logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-997%2F997-8b5cf6?logo=cplusplus&logoColor=white)
![Java](https://img.shields.io/badge/Java-997%2F997-f59e0b?logo=openjdk&logoColor=white)
![Total](https://img.shields.io/badge/solutions-2%2C991-3ddc97)

Three complete language tracks, strict answer verification, benchmarks, and a
generated solution browser in one repository.

</div>

![Project overview](docs/images/project-overview.svg)

> [!WARNING]
> This is a solutions repository. Source files contain algorithms and expected
> answers, so browse with care if you want to solve the problems yourself.

## What is this?

This repository is a searchable, testable archive of solutions to
[Project Euler](https://projecteuler.net/) Problems **1 through 997**. Every
tracked problem has a standalone implementation in each of three languages:

| Language | Coverage | Standard | Example |
|:--|--:|:--|:--|
| Python | **997 / 997** | Python 3.12+ | [`python/0001.py`](python/0001.py) |
| C++ | **997 / 997** | C++20 | [`cpp/0001.cpp`](cpp/0001.cpp) |
| Java | **997 / 997** | Java 21 | [`java/Problem0001.java`](java/Problem0001.java) |
| **Total** | **2,991 programs** |  |  |

The project is more than a collection of answer files. It also includes:

- a central problem catalog and per-language coverage manifest;
- strict compilers and answer-checking validators;
- unit tests for the manifest, archive fetcher, site builder, and provenance;
- a repeatable Python benchmark runner;
- data files for problems that depend on supplied resources;
- a generated static website for searching and reading solutions;
- an archive fetcher for discovering newly published problems;
- GitHub Actions coverage for every push and pull request.

The current snapshot ends at **Problem 997, “Dice Box.”** “997 / 997” means
complete coverage of this repository's manifest; the archive fetcher is how the
project discovers anything published later.

## Table of contents

- [How the repository works](#how-the-repository-works)
- [Quick start](#quick-start)
- [Run a solution](#run-a-solution)
- [Solution format](#solution-format)
- [Validation and CI](#validation-and-ci)
- [Solution browser](#solution-browser)
- [Benchmarking](#benchmarking)
- [Repository map](#repository-map)
- [Adding future problems](#adding-future-problems)
- [Automation](#automation)
- [Licensing, credits, and responsible use](#licensing-credits-and-responsible-use)

## How the repository works

```mermaid
flowchart LR
    M["manifest.json<br/>IDs, titles, URLs, coverage"]
    P["python/000N.py"]
    C["cpp/000N.cpp"]
    J["java/Problem000N.java"]
    D["data/<br/>problem resources"]

    M --> V["Validation tools"]
    P --> V
    C --> V
    J --> V
    D --> P
    D --> C
    D --> J

    M --> S["Static-site builder"]
    P --> S
    C --> S
    J --> S

    V --> CI["GitHub Actions"]
    S --> W["Searchable solution browser"]
```

[`manifest.json`](manifest.json) is the catalog. It stores each problem's
title, Project Euler URL, fetch date, and solved state for Python, C++, and
Java. The validators compare that catalog with the source tree, while the site
builder combines both into one page per problem.

## Quick start

### Prerequisites

| Tool | Used for |
|:--|:--|
| Python 3.12 or newer | Python solutions, validators, benchmarks, and website |
| A C++20 compiler | C++ solutions and C++ validation |
| JDK 21 | Java solutions and Java validation |

Create a virtual environment and install the Python dependencies:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
```

The Python dependency set includes Flask, Beautiful Soup, Requests, NumPy,
Numba, SymPy, and mpmath. C++ and Java solutions do not need third-party
package managers.

## Run a solution

All solution programs print their computed answer as the final non-empty line.
The validators compare that line with the `Answer:` value in the source header.

### Python

```bash
.venv/bin/python python/0001.py
```

### C++20

```bash
c++ -std=c++20 -O2 cpp/0001.cpp -o /tmp/euler-0001
/tmp/euler-0001
```

### Java 21

```bash
javac --release 21 -d /tmp/euler-java java/Problem0001.java
java -ea -cp /tmp/euler-java Problem0001
```

Replace `0001` with any zero-padded problem ID through `0997`. Java filenames
and public class names use the `ProblemNNNN` form.

## Solution format

Each implementation follows a small contract:

1. **Predictable filename** — `000N.py`, `000N.cpp`, or `Problem000N.java`.
2. **Source metadata** — problem number, title, canonical URL, and expected
   answer appear in the leading comment.
3. **Standalone entry point** — the file can be compiled or executed directly
   from the repository root.
4. **Machine-checkable output** — the final non-empty output line is the
   computed answer.

For example:

```text
Project Euler Problem 1: Multiples of 3 or 5
https://projecteuler.net/problem=1

Answer: 233168
```

Algorithms range from direct number theory and combinatorics to dynamic
programming, graph algorithms, exact arithmetic, sieves, matrix methods, and
optimized numerical routines. File-backed problems read their inputs from
[`data/`](data/).

## Validation and CI

### Structural audit

Check manifest coverage, filenames, required metadata, answer headers, Python
syntax, and warning-free Python compilation:

```bash
.venv/bin/python scripts/validate_solutions.py
.venv/bin/python scripts/validate_provenance.py
.venv/bin/python -m unittest discover -s tests -v
```

### Python answer checks

Run the catalog-spanning set used in CI:

```bash
.venv/bin/python scripts/validate_solutions.py \
  --run ci --jobs 2 --timeout 180
```

Run selected IDs or inclusive ranges:

```bash
.venv/bin/python scripts/validate_solutions.py \
  --run 1,22,985-997 --jobs 4
```

Run every Python solution:

```bash
.venv/bin/python scripts/validate_solutions.py \
  --run all --jobs 4 --timeout 300
```

Some full-scale mathematical programs are intentionally expensive. The
exhaustive Python run therefore needs a generous per-solution timeout and is
not repeated on every push.

### C++ answer checks

Compile every C++ solution with C++20, optimization, pedantic mode, and strict
warnings; then execute it and compare its answer:

```bash
.venv/bin/python scripts/validate_cpp.py --jobs 2
```

Validate only a selection:

```bash
.venv/bin/python scripts/validate_cpp.py \
  --problems 1,254,399-415 --jobs 4
```

Use `--check-only` to audit coverage, filenames, and headers without compiling.

### Java answer checks

Compile every Java solution with Java 21 and `-Xlint:all -Werror`; then run it
with assertions enabled and compare its answer:

```bash
.venv/bin/python scripts/validate_java.py --jobs 4
```

Validate only a selection:

```bash
.venv/bin/python scripts/validate_java.py \
  --problems 1,254,399-415 --jobs 4
```

Use `--check-only` to audit coverage, filenames, public classes, and headers
without compiling.

### What CI verifies

The [`CI` workflow](.github/workflows/ci.yml) runs on pushes, pull requests,
and manual dispatches. It:

- checks all 997 manifest entries and Python source files;
- validates adapted-solution attribution metadata;
- runs the repository tooling unit tests;
- runs a deterministic, catalog-spanning Python answer suite;
- strictly compiles and answer-checks all 997 C++ solutions;
- strictly compiles and answer-checks all 997 Java solutions;
- rebuilds the static browser and confirms that all 997 problem pages exist.

The status badge at the top of this README reflects the latest workflow run.
The Python `--run all` command is the explicit exhaustive Python answer check;
CI uses the representative set to keep fresh-runner time practical. The
[`Full Python verification`](.github/workflows/full-python.yml) workflow runs
all 997 Python answers in ten shards on a monthly schedule and on demand.

## Solution browser

![Generated solution browser preview](docs/images/solution-browser-preview.svg)

The repository includes a dark, responsive browser generated entirely from
the manifest and source files. It provides:

- instant search by problem number or title;
- coverage badges for all three languages;
- one page per problem;
- Python, Java, and C++ tabs with syntax highlighting;
- a link back to the canonical Project Euler problem;
- a local “Fetch new problems” action.

Build and validate the static site:

```bash
.venv/bin/python scripts/build_site.py
.venv/bin/python scripts/validate_solutions.py --check-site
```

Start the local server:

```bash
.venv/bin/python website/api/server.py
```

Then open [http://127.0.0.1:5050/](http://127.0.0.1:5050/).

The generated `website/dist/` directory is intentionally ignored by Git. It
can always be recreated from [`manifest.json`](manifest.json) and the three
solution directories. The fetch button requires the local Flask server because
it calls the local `POST /fetch` endpoint; it is automatically hidden on static
deployments.

The [`Pages`](.github/workflows/pages.yml) workflow builds, validates, and
deploys the browser from `main`. Before its first run, enable GitHub Pages with
**GitHub Actions** as the publishing source in the repository settings, then
dispatch the workflow.

## Benchmarking

The benchmark runner executes Python solutions in isolated subprocesses,
checks every answer, records wall-clock time, and fails on wrong answers or
timeouts.

Benchmark the CI selection, sorted from slowest to fastest:

```bash
.venv/bin/python scripts/benchmark_solutions.py ci
```

Benchmark selected problems and save machine-readable output:

```bash
.venv/bin/python scripts/benchmark_solutions.py 986,989,994 \
  --json benchmarks/latest.json
```

Use `--jobs` for throughput experiments. Keep the default single job when you
want comparable per-problem timings. The committed
[`benchmarks/latest.json`](benchmarks/latest.json) is an optimized baseline for
Problems 986, 989, and 994, including machine, Python version, answers, and
timings.

## Repository map

```text
project-euler/
├── python/                  # 0001.py … 0997.py
├── cpp/                     # 0001.cpp … 0997.cpp + compatibility helpers
├── java/                    # Problem0001.java … Problem0997.java
├── data/                    # Input resources supplied for file-backed problems
├── benchmarks/
│   └── latest.json          # Committed Python benchmark baseline
├── scripts/
│   ├── validate_solutions.py
│   ├── validate_provenance.py
│   ├── validate_cpp.py
│   ├── validate_java.py
│   ├── benchmark_solutions.py
│   ├── build_site.py
│   └── fetch_archive.py
├── tests/
│   └── test_tooling.py       # Standard-library tests for repository tooling
├── website/
│   ├── api/server.py        # Local static server + archive-fetch endpoint
│   └── dist/                # Generated locally; ignored by Git
├── .github/
│   ├── dependabot.yml
│   └── workflows/           # CI, Pages, archive, and exhaustive Python jobs
├── CONTRIBUTING.md          # Contribution and attribution requirements
├── THIRD_PARTY_NOTICES.md   # Audited provenance and upstream terms
├── manifest.json
└── requirements.txt
```

Notable C++ helpers provide portable integer compatibility and support for
adapted implementations. Most solutions remain independent single-file
programs, which makes individual compilation and experimentation simple.

## Adding future problems

Check the live Project Euler archive:

```bash
.venv/bin/python scripts/fetch_archive.py
```

The fetcher scrapes the archive, compares it with the manifest, and appends new
entries in numeric order with all language flags initially set to `false`.

For a read-only check that returns a nonzero status when new problems exist:

```bash
.venv/bin/python scripts/fetch_archive.py --check
```

For each new problem:

1. Add `python/NNNN.py`, `cpp/NNNN.cpp`, and
   `java/ProblemNNNN.java`.
2. Preserve the standard title, URL, and `Answer:` metadata header.
3. Ensure each program prints only its computed answer as the final non-empty
   line.
4. Change the matching `solved.python`, `solved.cpp`, and `solved.java` flags
   in [`manifest.json`](manifest.json) to `true`.
5. Validate the new ID in all three languages.
6. Rebuild and validate the website.

Example:

```bash
.venv/bin/python scripts/validate_solutions.py --run 998
.venv/bin/python scripts/validate_cpp.py --problems 998
.venv/bin/python scripts/validate_java.py --problems 998
.venv/bin/python scripts/build_site.py
.venv/bin/python scripts/validate_solutions.py --check-site
```

## Automation

- [`CI`](.github/workflows/ci.yml) validates every push and pull request.
- [`Pages`](.github/workflows/pages.yml) publishes the generated solution
  browser on demand after GitHub Pages is enabled.
- [`Full Python verification`](.github/workflows/full-python.yml) executes all
  997 Python solutions monthly and on demand.
- [`Archive monitor`](.github/workflows/archive-monitor.yml) checks Project
  Euler weekly and fails visibly when the manifest needs updating.
- [Dependabot](.github/dependabot.yml) checks Python and GitHub Actions
  dependencies monthly.

## Licensing, credits, and responsible use

- Problem titles, statements, and supplied resource files originate from
  [Project Euler](https://projecteuler.net/).
- Adapted implementations retain source notes in their file headers, including
  links to [EulerSolve](https://eulersolve.org/) where applicable.
- This repository is intended for learning, comparison, regression testing,
  and performance exploration.

The collection has mixed provenance and does not currently declare a single
repository-wide open-source license. See
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for the audited source
families, reuse notes, and preservation requirements. Contributions should
follow [`CONTRIBUTING.md`](CONTRIBUTING.md), especially when adapting an
external algorithm or implementation.

Project Euler problems are most rewarding when attempted independently. If you
have an active Project Euler account, respect the site's rules and community
guidance rather than using this archive to submit copied answers.
