# Contributing

Contributions should preserve the repository's core promise: every tracked
solution is standalone, attributable, and machine-verifiable.

## Before contributing

1. Read [`README.md`](README.md) for the repository structure and development
   commands.
2. Read [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) before adapting code
   from another project.
3. Keep changes focused. Avoid mixing solution work, tooling changes, and
   unrelated formatting in one commit.

## Adding or changing a solution

Solution filenames follow these conventions:

- Python: `python/NNNN.py`
- C++: `cpp/NNNN.cpp`
- Java: `java/ProblemNNNN.java`, with a matching public class

Every solution must:

- include the problem number, title, and canonical Project Euler URL;
- include an `Answer:` header;
- compute the target answer rather than merely print a stored answer constant;
- print the computed answer as its final non-empty output line;
- run from the repository root;
- keep any required resource file under `data/`;
- preserve all existing attribution notices.

If an algorithm or implementation is adapted from another source, add this
block near the top of the file:

```text
Algorithm adapted from <author or project>:
https://direct.example/source/page
```

Use a direct HTTPS source URL. Confirm that the upstream terms allow the
intended use, retain any notices they require, and update
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) when introducing a new
source family. Do not submit code with unknown or unverifiable provenance.

## Manifest changes

[`manifest.json`](manifest.json) is numerically ordered. A new entry begins
with each language flag set to `false`; change a flag to `true` only after the
matching source file exists and passes its validator.

Do not hand-copy future titles if the archive fetcher can retrieve them:

```bash
.venv/bin/python scripts/fetch_archive.py
```

## Required checks

Run the checks relevant to your change:

```bash
.venv/bin/python scripts/validate_solutions.py
.venv/bin/python scripts/validate_provenance.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_cpp.py --check-only
.venv/bin/python scripts/validate_java.py --check-only
```

For changed solution IDs, also execute exact answer checks:

```bash
.venv/bin/python scripts/validate_solutions.py --run 1,985-997
.venv/bin/python scripts/validate_cpp.py --problems 1,985-997
.venv/bin/python scripts/validate_java.py --problems 1,985-997
```

For site or manifest changes:

```bash
.venv/bin/python scripts/build_site.py
.venv/bin/python scripts/validate_solutions.py --check-site
```

Before committing:

```bash
git diff --check
```

## Pull-request checklist

- [ ] Source metadata and answer headers are complete.
- [ ] Answers are computed and verified.
- [ ] Manifest flags match the source tree.
- [ ] Existing attribution is preserved.
- [ ] New adaptation sources have direct links and compatible reuse terms.
- [ ] Third-party notices are updated when needed.
- [ ] Relevant validation commands pass.
- [ ] Generated `website/dist/` files are not committed.
