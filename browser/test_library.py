"""Run after building the static site with python3 browser/build.py."""

import json
import os
import re
import unicodedata
import unittest
from urllib.parse import unquote

import build


class Library(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = (build.DIST / "index.html").read_text()
        cls.data = json.loads(
            cls.site.split("curves}=", 1)[1].split(";\nconst $=", 1)[0]
        )

    def test_browser_matches_sources(self):
        self.assertEqual(self.data, build.library())

    def test_lead_files(self):
        entries = self.data["leads"]
        paths = {
            path.relative_to(build.ROOT).as_posix()
            for path in build.ROOT.glob("leads/*.md")
        }
        self.assertEqual(paths, {p["path"] for p in entries.values()})
        for k, row in entries.items():
            text = (build.ROOT / row["path"]).read_text()
            self.assertTrue(text.startswith(f"# {row['title']}\n\n**Lead {k}**"))
            self.assertIn(row["proposal"], text)
            for source in row["sources"]:
                self.assertIn(k, self.data["sources"][source]["leads"])

    def test_collections(self):
        for key, folder, pattern in [
            ("pages", "techniques", "*/*.md"),
            ("guides", "guides", "*.md"),
            ("cases", "cases", "*.md"),
        ]:
            paths = {p.stem: p for p in (build.ROOT / folder).glob(pattern)}
            self.assertTrue(paths)
            self.assertEqual(paths.keys(), self.data[key].keys())
            for slug, path in paths.items():
                entry = self.data[key][slug]
                if key != "cases":
                    self.assertEqual(
                        entry["path"], path.relative_to(build.ROOT).as_posix()
                    )
                self.assertEqual(entry["title"], path.read_text().splitlines()[0][2:])
        self.assertEqual(
            {c for t in self.data["pages"].values() for c in t["cases"]},
            self.data["cases"].keys(),
        )

    def test_scoring(self):
        for group in ("pages", "leads"):
            for k, p in self.data[group].items():
                self.assertEqual(p["score"], sum(p[x] for x in build.LIMITS), k)
        for k in ("L013", "L029", "L125B"):
            self.assertEqual(self.data["leads"][k]["evidence"], 0)
        for axis, limit in build.LIMITS.items():
            with self.assertRaises(ValueError):
                build.score(
                    {**self.data["pages"]["differential-replay"], axis: limit + 1}
                )

    def test_chart(self):
        rows = self.data["curves"]
        for run in {r["run"] for r in rows}:
            for arm in ("ga", "random"):
                group = [r for r in rows if r["run"] == run and r["arm"] == arm]
                self.assertEqual(
                    [int(r["generation"]) for r in group], list(range(1, 25))
                )
                values = [float(r["best_so_far"]) for r in group]
                self.assertEqual(values, sorted(values))

    def test_links(self):
        for url in (
            "https://example.org/?token=private",
            "https://user:@example.org/",
            "https://localhost/",
            "https://example.org/?utm_source=demo",
        ):
            with self.assertRaises(ValueError):
                build.key(url)

    def test_public_text(self):
        deny = [
            s.strip().casefold()
            for s in os.getenv("PUBLIC_DENY_TERMS", "").split(",")
            if s.strip()
        ]
        private = re.compile(
            r"(?:/(?:home|Users|root|tmp|run/user)/|[~]/|file[:]//|[a-z]:\\Users\\)"
            r"|[\w.+-]+@[\w.-]+\.[a-z]{2,}|\b\d{3}-\d{2}-\d{4}\b"
            r"|\b(?:10|127|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.(?:\d{1,3}\.){1,2}\d{1,3}\b"
            r"|\b[\da-f]{8}-(?:[\da-f]{4}-){3}[\da-f]{12}\b"
            r"|\b(?:gh[pousr]_[\w-]{20,}|sk-[\w-]{20,}|AKIA[A-Z\d]{16})\b"
            r'|"(?:locators|lead_locators|board|sha256|documents|headings)"\s*:'
            r"|\b(?:board (?:message )?#?\d+|trace [\w-]+ step \d+|\d{8}T\d{2,6}Z)\b",
            re.IGNORECASE,
        )
        for path in build.ROOT.rglob("*"):
            name = path.relative_to(build.ROOT)
            if {".git", ".ruff_cache", "__pycache__", ".venv"} & set(name.parts):
                continue
            self.assertFalse(path.is_symlink(), "Unexpected symlink in release")
            if not path.is_file():
                continue
            text = unicodedata.normalize(
                "NFKC", unquote(str(name) + "\n" + path.read_text())
            ).casefold()
            if private.search(text) or any(term in text for term in deny):
                self.fail(f"Review potentially identifying text in {name}")
