"""The API, offline browser and Markdown must describe the same public records."""

import json
import sqlite3
import unittest
from contextlib import closing
from urllib.parse import urlencode

import api
import build


def request(path, method="GET", expected=200, **params):
    response = []
    env = {
        "PATH_INFO": "/api/" + path,
        "QUERY_STRING": urlencode(params),
        "REQUEST_METHOD": method,
    }
    data = b"".join(
        api.application(
            env, lambda status, headers: response.append((status, dict(headers)))
        )
    )
    status, headers = response[0]
    if int(status.split()[0]) != expected:
        raise AssertionError((path, status, data[:80]))
    if method == "HEAD":
        return headers, data
    return json.loads(data)


class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.library = build.library()
        cls.tables = {
            k: cls.library["pages" if k == "techniques" else k] for k in api.COLLECTIONS
        }

    def test_catalog(self):
        meta = request("meta", include_sources="false")
        self.assertNotIn("sources", meta)
        self.assertEqual(meta["total"], len(self.tables["techniques"]))
        self.assertEqual(
            meta["collections"], {k: len(v) for k, v in self.tables.items()}
        )
        self.assertEqual(
            sum(x["count"] for x in meta["sourceTypes"]), meta["sourceCount"]
        )
        self.assertEqual(len(request("meta")["sources"]), meta["sourceCount"])
        manifest = build.DIST / "release.json"
        if manifest.exists():
            self.assertEqual(meta["commit"], json.loads(manifest.read_text())["commit"])

    def test_database_contains_only_public_records(self):
        uri = api.CATALOG.as_uri() + "?mode=ro&immutable=1"
        with closing(sqlite3.connect(uri, uri=True)) as db:
            seen = set()
            for group, key, brief, payload in db.execute(
                "SELECT collection,id,metadata,details FROM entry"
            ):
                seen.add((group, key))
                row = self.tables[group][key]
                detail = json.loads(payload)
                self.assertNotIn("body", json.loads(brief))
                self.assertEqual(row["title"], detail["name"])
                self.assertEqual(detail["id"], key)
                if group == "sources":
                    self.assertLessEqual(
                        detail.keys(),
                        row.keys()
                        | {
                            "name",
                            "summary",
                            "locator",
                            "citation_urls",
                            "source_kind",
                            "count",
                            "categories",
                        },
                    )
                    self.assertEqual(detail["source_kind"], row["kind"])
                    self.assertEqual(detail["applications"], row["applications"])
                else:
                    path = row.get("path", f"cases/{key}.md")
                    self.assertEqual(detail["body"], (build.ROOT / path).read_text())
            self.assertEqual(seen, {(k, i) for k, t in self.tables.items() for i in t})
            with self.assertRaises(sqlite3.OperationalError):
                db.execute("CREATE TABLE forbidden (id)")

    def test_search(self):
        combined = request(
            "techniques", q="partial fills", category="execution", match="all"
        )
        self.assertEqual(combined["match"], "all")
        self.assertIn("partial-fills", {r["id"] for r in combined["items"]})
        self.assertTrue(all(x["category"] == "execution" for x in combined["items"]))
        unknown = "yyzzotherwisemissing"
        self.assertEqual(
            request("techniques", q="commission " + unknown)["match"], "any"
        )
        self.assertEqual(
            request("techniques", q="commission " + unknown, match="all")["total"], 0
        )
        self.assertEqual(
            request("techniques", q="H + B", match="literal")["match"], "literal"
        )
        self.assertEqual(
            request("techniques", q='*" OR (' + unknown, match="all")["total"], 0
        )
        row = request("techniques/pending-exposure")
        self.assertIn("Opposing orders", row["body"])
        self.assertTrue(request("cases", technique="pending-exposure")["total"])
        self.assertTrue(request("techniques", outcome="rejected")["total"])

    def test_exact_lookup(self):
        for query in ("partial fills", "partial-fills", "PARTIAL-FILLS"):
            self.assertEqual(
                request("techniques", q=query, limit=1)["items"][0]["id"],
                "partial-fills",
            )
        self.assertEqual(request("leads", q="w094", limit=1)["items"][0]["id"], "W094")
        self.assertFalse(
            request("sources", kind="project", source_kind="reddit")["items"]
        )
        self.assertEqual(
            request("sources", kind="external")["total"], len(self.tables["sources"])
        )
        self.assertFalse(request("leads", min_score="9" * 50)["items"])
        self.assertEqual(request("guides", offset="9" * 50), request("guides"))

    def test_links_and_source_aliases(self):
        url = "https://www.reddit.com/r/algotrading/comments/1ltvy22/"
        row = request("sources/src-22a2d4287fad")
        for ref in (
            url,
            row["id"],
            "https://old.reddit.com/r/algotrading/comments/1ltvy22/thread/",
        ):
            ids = {x["id"] for x in request("techniques", source=ref)["items"]}
            self.assertEqual(ids, set(row["techniques"]) | set(row["applications"]))
        self.assertIn(
            "pending-exposure",
            {t["id"] for t in request("techniques", citation=url)["items"]},
        )
        self.assertEqual(
            request("sources", source_kind="reddit")["total"],
            sum(s["kind"] == "reddit" for s in self.tables["sources"].values()),
        )
        alias = next(v for v in self.tables["sources"].values() if v["aliases"])
        self.assertEqual(request("sources/" + alias["aliases"][0])["id"], alias["id"])
        example = next(v for v in self.tables["sources"].values() if v["applications"])
        key = next(iter(example["applications"]))
        self.assertIn(example["id"], request("techniques/" + key)["applied_sources"])
        self.assertTrue(request("sources", technique=key)["total"])

    def test_pagination(self):
        for group, table in self.tables.items():
            listing = request(group)
            self.assertEqual(listing["total"], len(table))
            self.assertEqual(len(listing["items"]), min(24, len(table)))
            self.assertEqual(
                request(group, offset=4, limit=2)["items"], listing["items"][4:6]
            )
            self.assertEqual(request(group, offset=len(table))["items"], [])
            self.assertTrue(request(group + "/" + listing["items"][0]["id"])["title"])
        self.assertEqual(len(request("sources", limit=9999)["items"]), 100)
        items = request("leads", sort="score", min_score=5)["items"]
        self.assertTrue(items)
        self.assertEqual(
            [i["score"] for i in items],
            sorted((i["score"] for i in items), reverse=True),
        )
        self.assertGreaterEqual(items[-1]["score"], 5)

    def test_read_only(self):
        for path in ("unknown", "techniques/unknown", "sources/missing", "leads/a/b"):
            self.assertIn("error", request(path, expected=404))
        self.assertIn("error", request("leads", method="POST", expected=405))
        headers, body = request("meta", method="HEAD")
        self.assertGreater(int(headers["Content-Length"]), 0)
        self.assertFalse(body)
        self.assertIn("error", request("techniques", q="x" * 9000, expected=400))
