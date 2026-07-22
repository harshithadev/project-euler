# Project Euler Solutions

Optimized solutions to [Project Euler](https://projecteuler.net) problems, starting with Python
(Java and C++ to follow), plus a small website for browsing them.

## Layout
- `python/000N.py` — one solution per problem, zero-padded 4-digit filename, algorithm/complexity noted in a header comment.
- `java/`, `cpp/` — scaffolded, populated in a later phase.
- `manifest.json` — source of truth: problem titles, URLs, and per-language solved status.
- `scripts/fetch_archive.py` — scrapes projecteuler.net/archives and adds stub entries for new problems.
- `scripts/build_site.py` — regenerates `website/dist` from `manifest.json` + the solution files.
- `website/api/server.py` — local dev server; serves the site and exposes `POST /fetch` for the site's "Fetch new problems" button.

## Running locally
```
python3 -m venv .venv
.venv/bin/pip install requests beautifulsoup4 flask numpy numba sympy
.venv/bin/python website/api/server.py
```
Then open http://127.0.0.1:5050/.
