from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock


REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import build_site  # noqa: E402
import fetch_archive  # noqa: E402
import validate_provenance  # noqa: E402
import validate_solutions  # noqa: E402


class ProblemSpecTests(unittest.TestCase):
    def test_ids_ranges_and_deduplication(self) -> None:
        available = set(range(1, 11))
        self.assertEqual(
            validate_solutions.parse_problem_spec("1,3-5,5,10", available),
            [1, 3, 4, 5, 10],
        )

    def test_rejects_descending_and_unknown_ranges(self) -> None:
        available = set(range(1, 11))
        with self.assertRaisesRegex(ValueError, "descending"):
            validate_solutions.parse_problem_spec("5-3", available)
        with self.assertRaisesRegex(ValueError, "unknown"):
            validate_solutions.parse_problem_spec("11", available)


class ArchiveTests(unittest.TestCase):
    def test_parse_archive_page(self) -> None:
        source = """
        <table id="problems_table">
          <tr><th>ID</th><th>Title</th></tr>
          <tr><td>998</td><td>A &amp; B</td></tr>
          <tr><td>999</td><td>Final Test</td></tr>
        </table>
        <script id="json_pagination_data" type="application/json">
          {"pages": 20}
        </script>
        """
        problems, pages = fetch_archive._parse_page(source)
        self.assertEqual(problems, {998: "A & B", 999: "Final Test"})
        self.assertEqual(pages, 20)

    def test_check_is_read_only_and_fetch_appends_unsolved_entries(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            manifest_path = Path(temporary) / "manifest.json"
            manifest_path.write_text(
                json.dumps(
                    {
                        "1": {
                            "title": "One",
                            "url": "https://projecteuler.net/problem=1",
                            "solved": {
                                "python": True,
                                "java": True,
                                "cpp": True,
                            },
                            "date_fetched": "2026-01-01",
                        }
                    }
                )
            )
            scraped = {1: "One", 2: "Two"}
            with (
                mock.patch.object(fetch_archive, "MANIFEST_PATH", manifest_path),
                mock.patch.object(
                    fetch_archive,
                    "scrape_all_problems",
                    return_value=scraped,
                ),
            ):
                original = manifest_path.read_text()
                self.assertEqual(fetch_archive.check_for_new_problems(), [2])
                self.assertEqual(manifest_path.read_text(), original)
                self.assertEqual(fetch_archive.fetch_new_problems(), [2])

            manifest = json.loads(manifest_path.read_text())
            self.assertEqual(list(manifest), ["1", "2"])
            self.assertEqual(
                manifest["2"]["solved"],
                {"python": False, "java": False, "cpp": False},
            )


class SiteTests(unittest.TestCase):
    def test_index_escapes_titles_and_exposes_language_coverage(self) -> None:
        manifest = {
            "1": {
                "title": "A < B",
                "url": "https://projecteuler.net/problem=1",
                "solved": {"python": True, "java": False, "cpp": True},
            }
        }
        output = build_site.render_index(manifest)
        self.assertIn("A &lt; B", output)
        self.assertNotIn("A < B", output)
        self.assertEqual(output.count('class="badge solved"'), 2)
        self.assertEqual(output.count('class="badge unsolved"'), 1)

    def test_build_produces_complete_pages_artifact(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            dist = Path(temporary) / "dist"
            dist.mkdir()
            (dist / "stale.html").write_text("stale")
            with mock.patch.object(build_site, "DIST_DIR", dist):
                build_site.build()

            manifest = json.loads(build_site.MANIFEST_PATH.read_text())
            pages = list((dist / "problems").glob("*.html"))
            self.assertEqual(len(pages), len(manifest))
            self.assertFalse((dist / "stale.html").exists())
            self.assertTrue((dist / ".nojekyll").is_file())
            self.assertTrue((dist / "index.html").is_file())
            self.assertIn("localFetchAvailable", (dist / "app.js").read_text())


class ProvenanceTests(unittest.TestCase):
    def test_repository_provenance_is_complete(self) -> None:
        report, errors = validate_provenance.validate()
        self.assertEqual(errors, [])
        self.assertEqual(
            {
                language: sum(counts.values())
                for language, counts in report.items()
            },
            {"Python": 997, "C++": 997, "Java": 997},
        )


if __name__ == "__main__":
    unittest.main()
