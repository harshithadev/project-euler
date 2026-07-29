"""
Regenerate website/dist as a static site from manifest.json + the solution
files in python/, java/, cpp/. Run directly (`python scripts/build_site.py`)
or import `build()` from the website API server after a fetch.
"""
import html
import json
from pathlib import Path
import shutil

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "manifest.json"
DIST_DIR = REPO_ROOT / "website" / "dist"

LANG_DIRS = {"python": "python", "java": "java", "cpp": "cpp"}
LANG_EXT = {"python": "py", "java": None, "cpp": "cpp"}  # java filename resolved specially


def problem_id_padded(pid: str) -> str:
    return pid.zfill(4)


def solution_path(pid: str, lang: str) -> Path | None:
    padded = problem_id_padded(pid)
    if lang == "python":
        path = REPO_ROOT / "python" / f"{padded}.py"
    elif lang == "cpp":
        path = REPO_ROOT / "cpp" / f"{padded}.cpp"
    elif lang == "java":
        path = REPO_ROOT / "java" / f"Problem{padded}.java"
    else:
        return None
    return path if path.exists() else None


def read_solutions(pid: str) -> dict[str, str]:
    solutions = {}
    for lang in ("python", "java", "cpp"):
        path = solution_path(pid, lang)
        if path is not None:
            solutions[lang] = path.read_text()
    return solutions


PAGE_HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Project Euler solutions in Python, Java, and C++">
<title>{title}</title>
<link rel="stylesheet" href="{root}styles.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/prismjs@1/themes/prism-tomorrow.min.css">
</head>
<body>
"""

PAGE_TAIL = """
<script src="https://cdn.jsdelivr.net/npm/prismjs@1/components/prism-core.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1/plugins/autoloader/prism-autoloader.min.js"></script>
</body>
</html>
"""

LANG_LABELS = {"python": "Python", "java": "Java", "cpp": "C++"}
PRISM_LANG = {"python": "python", "java": "java", "cpp": "cpp"}


def render_index(manifest: dict) -> str:
    cards = []
    for pid, entry in manifest.items():
        solved = entry["solved"]
        badges = "".join(
            f'<span class="badge {"solved" if solved.get(lang) else "unsolved"}">{label}</span>'
            for lang, label in LANG_LABELS.items()
        )
        cards.append(f"""
        <a class="card" href="problems/{pid}.html" data-id="{pid}" data-title="{html.escape(entry['title']).lower()}">
          <div class="card-id">#{pid}</div>
          <div class="card-title">{html.escape(entry['title'])}</div>
          <div class="card-badges">{badges}</div>
        </a>""")

    body = f"""
<header class="site-header">
  <h1>Project Euler Solutions</h1>
  <div class="header-actions">
    <input id="search" type="search" placeholder="Search by number or title..."
           aria-label="Search problems" autocomplete="off">
    <button id="fetch-btn">Fetch new problems</button>
    <span id="fetch-status"></span>
  </div>
</header>
<main>
  <div class="grid" id="problem-grid">
    {''.join(cards)}
  </div>
</main>
<script src="app.js"></script>
"""
    return PAGE_HEAD.format(title="Project Euler Solutions", root="") + body + PAGE_TAIL


def render_problem_page(pid: str, entry: dict, solutions: dict[str, str]) -> str:
    tabs = []
    panels = []
    for i, (lang, code) in enumerate(solutions.items()):
        active = "active" if i == 0 else ""
        tabs.append(f'<button class="tab {active}" data-lang="{lang}">{LANG_LABELS[lang]}</button>')
        panels.append(
            f'<pre class="code-panel {active}" data-lang="{lang}">'
            f'<code class="language-{PRISM_LANG[lang]}">{html.escape(code)}</code></pre>'
        )

    if not solutions:
        tabs_html = ""
        panels_html = '<p class="no-solution">Not solved yet.</p>'
    else:
        tabs_html = f'<div class="tabs">{"".join(tabs)}</div>'
        panels_html = "".join(panels)

    body = f"""
<header class="site-header">
  <h1><a href="../index.html">Project Euler Solutions</a></h1>
</header>
<main class="problem-page">
  <a class="back-link" href="../index.html">&larr; All problems</a>
  <h2>#{pid}: {html.escape(entry['title'])}</h2>
  <p><a href="{entry['url']}" target="_blank" rel="noopener">View on projecteuler.net</a></p>
  {tabs_html}
  {panels_html}
</main>
<script src="../app.js"></script>
"""
    return PAGE_HEAD.format(title=f"#{pid} {entry['title']}", root="../") + body + PAGE_TAIL


CSS = """
:root {
  --bg: #0f1117; --panel: #171a23; --text: #e6e8ef; --muted: #8b90a3;
  --accent: #5b8cff; --solved: #3ddc97; --unsolved: #3a3f52; --border: #262a38;
}
* { box-sizing: border-box; }
body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: var(--bg); color: var(--text); }
.site-header { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem; padding: 1.25rem 1.5rem; border-bottom: 1px solid var(--border); }
.site-header h1 { font-size: 1.25rem; margin: 0; }
.site-header a { color: var(--text); text-decoration: none; }
.header-actions { display: flex; align-items: center; gap: 0.75rem; }
#search { background: var(--panel); border: 1px solid var(--border); color: var(--text); padding: 0.5rem 0.75rem; border-radius: 6px; min-width: 220px; }
#fetch-btn { background: var(--accent); color: white; border: none; padding: 0.5rem 1rem; border-radius: 6px; cursor: pointer; font-weight: 600; }
#fetch-btn:disabled { opacity: 0.6; cursor: default; }
#fetch-status { color: var(--muted); font-size: 0.85rem; }
main { padding: 1.5rem; max-width: 1100px; margin: 0 auto; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 1rem; }
.card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 1rem; text-decoration: none; color: var(--text); transition: border-color 0.15s; }
.card:hover { border-color: var(--accent); }
.card-id { color: var(--muted); font-size: 0.8rem; }
.card-title { font-weight: 600; margin: 0.35rem 0 0.6rem; }
.card-badges { display: flex; gap: 0.35rem; flex-wrap: wrap; }
.badge { font-size: 0.7rem; padding: 0.15rem 0.5rem; border-radius: 999px; background: var(--unsolved); color: var(--muted); }
.badge.solved { background: rgba(61, 220, 151, 0.15); color: var(--solved); }
.back-link { color: var(--accent); text-decoration: none; font-size: 0.9rem; }
.problem-page h2 { margin-top: 1rem; }
.tabs { display: flex; gap: 0.5rem; margin: 1rem 0 0; }
.tab { background: var(--panel); border: 1px solid var(--border); color: var(--muted); padding: 0.5rem 1rem; border-radius: 6px 6px 0 0; cursor: pointer; }
.tab.active { color: var(--text); border-bottom-color: var(--bg); background: var(--bg); }
.code-panel { display: none; margin: 0; border: 1px solid var(--border); border-radius: 0 8px 8px 8px; padding: 1rem; overflow-x: auto; }
.code-panel.active { display: block; }
.no-solution { color: var(--muted); }
@media (max-width: 640px) {
  .site-header { flex-direction: column; align-items: stretch; }
  #search { min-width: 0; flex: 1; }
}
"""

APP_JS = """
document.addEventListener("DOMContentLoaded", () => {
  const search = document.getElementById("search");
  if (search) {
    search.addEventListener("input", () => {
      const q = search.value.trim().toLowerCase();
      document.querySelectorAll("#problem-grid .card").forEach((card) => {
        const match = card.dataset.id.includes(q) || card.dataset.title.includes(q);
        card.style.display = match ? "" : "none";
      });
    });
  }

  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      const lang = tab.dataset.lang;
      document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("active", t === tab));
      document.querySelectorAll(".code-panel").forEach((p) => p.classList.toggle("active", p.dataset.lang === lang));
    });
  });

  const fetchBtn = document.getElementById("fetch-btn");
  const status = document.getElementById("fetch-status");
  const localHosts = new Set(["127.0.0.1", "localhost", "::1"]);
  const localFetchAvailable = localHosts.has(window.location.hostname);
  if (fetchBtn && !localFetchAvailable) {
    fetchBtn.hidden = true;
    if (status) status.hidden = true;
  }
  if (fetchBtn && localFetchAvailable) {
    fetchBtn.addEventListener("click", async () => {
      fetchBtn.disabled = true;
      status.textContent = "Checking projecteuler.net...";
      try {
        const res = await fetch("http://127.0.0.1:5050/fetch", { method: "POST" });
        const data = await res.json();
        if (data.new_ids && data.new_ids.length) {
          status.textContent = `Found ${data.new_ids.length} new problem(s). Reloading...`;
          setTimeout(() => location.reload(), 1200);
        } else {
          status.textContent = "Up to date, no new problems.";
        }
      } catch (err) {
        status.textContent = "Fetch failed - is the local API server running?";
      } finally {
        fetchBtn.disabled = false;
      }
    });
  }
});
"""


def build() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text())
    if DIST_DIR.is_dir():
        shutil.rmtree(DIST_DIR)
    problems_dir = DIST_DIR / "problems"
    problems_dir.mkdir(parents=True, exist_ok=True)

    (DIST_DIR / ".nojekyll").touch()
    (DIST_DIR / "styles.css").write_text(CSS)
    (DIST_DIR / "app.js").write_text(APP_JS)
    (DIST_DIR / "index.html").write_text(render_index(manifest))

    for pid, entry in manifest.items():
        solutions = read_solutions(pid)
        (problems_dir / f"{pid}.html").write_text(render_problem_page(pid, entry, solutions))

    print(f"Built site for {len(manifest)} problems into {DIST_DIR}")


if __name__ == "__main__":
    build()
