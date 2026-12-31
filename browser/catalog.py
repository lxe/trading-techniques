"""Build a read-only search database from the same public records as the HTML."""

import json
import sqlite3
import tempfile
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "browser/.generated/catalog.sqlite"

SCHEMA = """
CREATE TABLE entry (
  collection TEXT, id TEXT, name TEXT, score INTEGER, checks INTEGER,
  links INTEGER, text TEXT, metadata TEXT, details TEXT,
  UNIQUE(collection, id)
);
CREATE TABLE facet (entry INTEGER, field TEXT, value TEXT, PRIMARY KEY(entry,field,value)) WITHOUT ROWID;
CREATE INDEX by_value ON facet(field, value, entry);
CREATE TABLE alias (reference TEXT PRIMARY KEY, source TEXT);
CREATE TABLE meta (compact INTEGER PRIMARY KEY, data TEXT);
CREATE VIRTUAL TABLE search USING fts5(
  name, summary, context, body, content='', tokenize='porter unicode61'
);
"""


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def records(data):
    pages, leads, refs = data["pages"], data["leads"], data["sources"]
    case_links = defaultdict(lambda: {"techniques": [], "leads": []})
    applications = defaultdict(dict)
    for sid, ref in refs.items():
        for technique, reason in ref["applications"].items():
            applications[technique][sid] = reason
    for collection, entries in (("techniques", pages), ("leads", leads)):
        for key, row in entries.items():
            for case in row["cases"]:
                case_links[case][collection].append(key)
            yield collection, {**row, "applications": applications[key]}
    for key, row in refs.items():
        linked = set(row["techniques"]) | row["applications"].keys()
        yield (
            "sources",
            {
                **row,
                "kind": "external",
                "source_kind": row["kind"],
                "locator": row["url"] or key,
                "citation_urls": [
                    url for url in [row["url"], *row["alternate_urls"]] if url
                ],
                "count": len(linked),
                "categories": sorted({pages[k]["category"] for k in linked}),
            },
        )
    for key, row in data["cases"].items():
        yield (
            "cases",
            {
                **row,
                "id": key,
                "path": f"cases/{key}.md",
                **case_links[key],
            },
        )
    for row in data["guides"].values():
        yield "guides", row


def insert(db, data, collection, row):
    name, key = row["title"], row["id"]
    raw = (ROOT / row["path"]).read_text() if "path" in row else ""
    summary = next(
        (
            row[k]
            for k in ("proposal", "body", "observation", "description")
            if row.get(k)
        ),
        "",
    ).split("\n\n", 1)[0]
    row = {**row, "name": name, "summary": summary}
    facets = defaultdict(set)
    context = [key]
    if collection == "sources":
        for locator in [key, *row["aliases"], *row["citation_urls"]]:
            db.execute("INSERT INTO alias VALUES (?,?)", (locator, key))
        if row["source_kind"] == "reddit":
            thread = row["url"].split("/comments/")[1].split("/")[0]
            db.execute(
                "INSERT INTO alias VALUES (?,?)", ("reddit:" + thread.lower(), key)
            )
        facets["category"].update(row["categories"])
        facets["source_kind"].add(row["source_kind"])
        facets["stage"].add(row["stage"])
        context.extend(
            [row["source_kind"], *row["topics"], *row["citation_urls"], *row["aliases"]]
        )
        context.extend(row["applications"].values())
    if collection in ("techniques", "leads"):
        sources = data["sources"]
        direct = row["sources"]
        facets["source"].update([*direct, *row["applications"]])
        facets["outcome"].update(row.get("statuses", []))
        if collection == "techniques":
            facets["category"].add(row["category"])
            context.append(data["categories"][row["category"]])
        for sid in direct:
            ref = sources[sid]
            for url in [ref["url"], *ref["alternate_urls"]]:
                if url and f"]({url})" in raw:
                    facets["citation"].add(url)
        row["applied_sources"] = sorted(row["applications"])
        row["lineage"] = {
            "sources": [
                {
                    "source_id": sid,
                    "title": sources[sid]["title"],
                    "url": sources[sid]["url"],
                }
                for sid in direct
            ],
            "source_urls": sorted(facets["citation"]),
        }
        context.extend(sources[sid]["title"] for sid in sorted(facets["source"]))
        for cid in row["cases"]:
            case = data["cases"][cid]
            context.extend((case["title"], case["observation"]))
    if collection == "cases":
        facets["outcome"].add(row["status"])
    for field in ("topic", "technique"):
        facets[field].update(row.get(field + "s", []))
    if collection == "sources":
        facets["technique"].update(row["applications"])
    brief = {
        k: v
        for k, v in row.items()
        if k
        not in {
            "body",
            "reference",
            "proposal",
            "rule",
            "test",
            "outcome",
            "observation",
            "reason",
            "check",
            "applications",
            "nonobviousness",
            "leverage",
            "rediscovery",
        }
    }
    detail = {**row, "body": raw} if raw else row
    context = "\n".join(context)
    text = f"{name}\n{summary}\n{context}\n{raw}".casefold()
    idx = db.execute(
        "INSERT INTO entry VALUES (?,?,?,?,?,?,?,?,?)",
        (
            collection,
            key,
            name,
            row.get("score"),
            row.get("reproducibility"),
            row.get("count", len(facets["source"])),
            text,
            encode(brief),
            encode(detail),
        ),
    ).lastrowid
    db.execute(
        "INSERT INTO search(rowid,name,summary,context,body) VALUES (?,?,?,?,?)",
        (idx, name, summary, context, raw),
    )
    db.executemany(
        "INSERT INTO facet VALUES (?,?,?)",
        ((idx, field, v) for field, values in facets.items() for v in sorted(values)),
    )


def generate(data, commit):
    CATALOG.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=CATALOG.parent) as tmp:
        target = Path(tmp) / CATALOG.name
        with closing(sqlite3.connect(target)) as db, db:
            db.executescript(SCHEMA)
            sources, totals = [], Counter()
            for collection, row in records(data):
                totals[collection] += 1
                insert(db, data, collection, row)
                if collection == "sources":
                    sources.append(
                        {
                            "id": row["id"],
                            "name": row["title"],
                            "kind": "external",
                            "source_kind": row["source_kind"],
                            "locator": row["locator"],
                            "count": row["count"],
                            "citation_urls": row["citation_urls"],
                        }
                    )
            counts = Counter(p["category"] for p in data["pages"].values())
            types = Counter(s["kind"] for s in data["sources"].values())
            meta = {
                "commit": commit,
                "total": totals["techniques"],
                "collections": totals,
                "categories": [
                    {"id": k, "name": n, "count": counts[k]}
                    for k, n in data["categories"].items()
                ],
                "outcomes": data["states"],
                "stages": data["stages"],
                "sourceCount": len(sources),
                "sourceTypes": [
                    {"kind": k, "name": n, "count": types[k]}
                    for k, n in data["kinds"].items()
                ],
            }
            db.execute("INSERT INTO meta VALUES (1,?)", (encode(meta),))
            db.execute(
                "INSERT INTO meta VALUES (0,?)", (encode({**meta, "sources": sources}),)
            )
            db.execute("INSERT INTO search(search) VALUES ('optimize')")
        target.replace(CATALOG)
