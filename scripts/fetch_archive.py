"""
Scrape https://projecteuler.net/archives for the full problem list and diff
it against manifest.json, adding stub entries for any newly discovered
problems. Run directly (`python scripts/fetch_archive.py`) or import
`fetch_new_problems()` from the website API server.
"""
import argparse
import json
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "manifest.json"
ARCHIVES_URL = "https://projecteuler.net/archives"
HEADERS = {"User-Agent": "Mozilla/5.0 (personal problem-tracking script)"}


def load_manifest() -> dict:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text())
    return {}


def save_manifest(manifest: dict) -> None:
    ordered = {k: manifest[k] for k in sorted(manifest, key=int)}
    MANIFEST_PATH.write_text(json.dumps(ordered, indent=2) + "\n")


def _parse_page(html: str) -> tuple[dict[int, str], int]:
    """Return ({problem_id: title}, total_pages) for one archives page."""
    soup = BeautifulSoup(html, "html.parser")
    problems = {}
    for row in soup.select("table#problems_table tr"):
        cells = row.find_all("td")
        if len(cells) < 2:
            continue  # header row
        problem_id = int(cells[0].get_text(strip=True))
        title = cells[1].get_text(strip=True)
        problems[problem_id] = title

    total_pages = 1
    pagination_tag = soup.find("script", id="json_pagination_data")
    if pagination_tag and pagination_tag.string:
        total_pages = json.loads(pagination_tag.string).get("pages", 1)
    return problems, total_pages


def scrape_all_problems() -> dict[int, str]:
    """Return {problem_id: title} for every problem listed in the archives."""
    resp = requests.get(ARCHIVES_URL, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    problems, total_pages = _parse_page(resp.text)

    for page in range(2, total_pages + 1):
        resp = requests.get(f"{ARCHIVES_URL};page={page}", headers=HEADERS, timeout=30)
        resp.raise_for_status()
        page_problems, _ = _parse_page(resp.text)
        problems.update(page_problems)

    return problems


def fetch_new_problems() -> list[int]:
    """Update manifest.json with any problems not already tracked. Returns the
    sorted list of newly discovered problem IDs."""
    manifest = load_manifest()
    scraped = scrape_all_problems()
    new_ids = sorted(pid for pid in scraped if str(pid) not in manifest)

    today = date.today().isoformat()
    for pid in new_ids:
        manifest[str(pid)] = {
            "title": scraped[pid],
            "url": f"https://projecteuler.net/problem={pid}",
            "solved": {"python": False, "java": False, "cpp": False},
            "date_fetched": today,
        }

    save_manifest(manifest)
    return new_ids


def check_for_new_problems() -> list[int]:
    """Return newly published problem IDs without changing the manifest."""
    manifest = load_manifest()
    scraped = scrape_all_problems()
    return sorted(pid for pid in scraped if str(pid) not in manifest)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="report new problems without updating manifest.json",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    new_ids = check_for_new_problems() if args.check else fetch_new_problems()
    if new_ids:
        print(f"Found {len(new_ids)} new problem(s): {new_ids}")
        return 1 if args.check else 0
    else:
        print("No new problems found; manifest is up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
