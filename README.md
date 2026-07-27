# Project Euler Solutions

[![CI](https://github.com/harshithadev/project-euler/actions/workflows/ci.yml/badge.svg)](https://github.com/harshithadev/project-euler/actions/workflows/ci.yml)

Solutions and supporting tools for [Project Euler](https://projecteuler.net).
Python coverage is complete for every problem currently tracked:
**997/997 problems solved**.

Each solution is an executable, zero-padded file such as
[`python/0001.py`](python/0001.py). It includes the problem title, URL, expected
answer, implementation, and usually statement-level assertions or small
cross-checks.

## Repository layout

- `python/000N.py` — one Python solution per problem.
- `data/` — Project Euler resources needed by early file-backed problems.
- `manifest.json` — titles, URLs, fetch dates, and per-language coverage.
- `scripts/validate_solutions.py` — coverage, metadata, syntax, answer, and
  generated-site validation.
- `scripts/benchmark_solutions.py` — repeatable subprocess benchmarks with
  answer verification.
- `scripts/build_site.py` — generates the static solution browser.
- `scripts/fetch_archive.py` — checks the Project Euler archive for new
  problems.
- `website/api/server.py` — local development server and archive-fetch API.
- `java/` and `cpp/` — reserved for future language coverage.

## Setup

Python 3.12 or newer is recommended.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
```

Run any solution directly:

```bash
.venv/bin/python python/0001.py
```

The final non-empty output line is the computed answer and must match the
`Answer:` value in the file header.

## Validation and CI

Run the complete structural audit for all 997 solutions:

```bash
.venv/bin/python scripts/validate_solutions.py
```

This verifies manifest/file agreement, required metadata, expected-answer
headers, and compilation of every Python source file.

Run the same representative answer suite used by CI:

```bash
.venv/bin/python scripts/validate_solutions.py \
  --run ci --jobs 2 --timeout 180
```

Specific IDs and inclusive ranges are supported:

```bash
.venv/bin/python scripts/validate_solutions.py \
  --run 1,22,985-997 --jobs 4
```

Use `--run all` for an exhaustive answer run. Some target-scale mathematical
programs are intentionally expensive, so the full suite needs a generous
timeout and is not part of every push.

GitHub Actions installs the declared dependencies, audits all 997 source files,
executes a catalog-spanning answer suite, and rebuilds and validates all 997
website pages on every push and pull request.

## Benchmarking

Benchmark the CI set, sorted from slowest to fastest:

```bash
.venv/bin/python scripts/benchmark_solutions.py ci
```

Benchmark selected problems and save machine-readable results:

```bash
.venv/bin/python scripts/benchmark_solutions.py 986,989,994 \
  --json benchmarks/latest.json
```

The benchmark runner executes each solution in an isolated subprocess, checks
its answer, records wall-clock time, and returns a failure if a solution is
wrong or times out. Use `--jobs` for throughput measurements; keep the default
of one job when comparing individual runtimes.

The committed [optimized-solution baseline](benchmarks/latest.json) records the
machine, Python version, answers, and timings for Problems 986, 989, and 994.

Problems 986, 989, and 994 use Numba-compiled versions of their mathematical
algorithms for their full target inputs. They compute their answers rather than
returning stored target constants.

## Website

Build the static browser:

```bash
.venv/bin/python scripts/build_site.py
.venv/bin/python scripts/validate_solutions.py --check-site
```

For local browsing with the archive-fetch endpoint:

```bash
.venv/bin/python website/api/server.py
```

Then open <http://127.0.0.1:5050/>.

The generated `website/dist/` directory is ignored by Git and can always be
recreated from the manifest and solution files.

## Fetching future problems

To check the live Project Euler archive and append newly published problems to
the manifest:

```bash
.venv/bin/python scripts/fetch_archive.py
```

New entries begin as unsolved. Add `python/NNNN.py`, include its `Answer:`
header, and switch its Python manifest flag to `true` once the solution passes
the validator.
