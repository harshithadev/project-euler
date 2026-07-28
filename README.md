# Project Euler Solutions

[![CI](https://github.com/harshithadev/project-euler/actions/workflows/ci.yml/badge.svg)](https://github.com/harshithadev/project-euler/actions/workflows/ci.yml)

Solutions and supporting tools for [Project Euler](https://projecteuler.net).
Current coverage:

- **Python: 997/997 problems**
- **C++: 997/997 problems** (Problems 1–997)
- **Java: 500/997 problems** (Problems 1–500)

Each solution is a zero-padded file such as
[`python/0001.py`](python/0001.py), [`java/Problem0001.java`](java/Problem0001.java), or [`cpp/0001.cpp`](cpp/0001.cpp). It
includes the problem title, URL, expected answer, and implementation.

## Repository layout

- `python/000N.py` — one Python solution per problem.
- `cpp/000N.cpp` — standalone C++20 solutions.
- `java/Problem000N.java` — standalone Java 21 solutions.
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

## Setup

Python 3.12 or newer is recommended.
A C++20 compiler is required for C++ validation.
JDK 21 is required for Java validation.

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

Compile and run a C++ solution:

```bash
c++ -std=c++20 -O2 cpp/0001.cpp -o /tmp/euler-0001
/tmp/euler-0001
```

Compile and run a Java solution:

```bash
javac --release 21 -d /tmp/euler-java java/Problem0001.java
java -cp /tmp/euler-java Problem0001
```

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

Compile every implemented C++ solution with strict warnings and verify its
answer:

```bash
.venv/bin/python scripts/validate_cpp.py --jobs 2
```

Compile every implemented Java solution with Java 21, strict warnings, and
answer verification:

```bash
.venv/bin/python scripts/validate_java.py --jobs 4
```

Use `--problems 1,254,399-415` to validate a selection, or `--check-only` to
audit Java coverage, filenames, classes, and headers without compiling.

GitHub Actions installs the declared dependencies, audits all 997 source files,
executes a catalog-spanning Python answer suite, compiles and runs every C++
solution and all 500 Java solutions, and rebuilds and validates all 997 website
pages on every push and pull request.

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

For C++, add `cpp/NNNN.cpp`, preserve the same header fields, switch the C++
manifest flag to `true`, and run `scripts/validate_cpp.py`.

For Java, add `java/ProblemNNNN.java` with a matching public class, switch the
Java manifest flag to `true`, and run `scripts/validate_java.py`.
