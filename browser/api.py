"""Read-only JSON API. Run after build.py or serve api:application with WSGI."""

import json
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
CATALOG = Path(os.environ.get("CATALOG_PATH", HERE / ".generated/catalog.sqlite"))
COLLECTIONS = ("techniques", "leads", "sources", "cases", "guides")
STOP = frozenset(
    [
        "a",
        "an",
        "and",
        "are",
        "as",
        "at",
        "be",
        "by",
        "can",
        "do",
        "does",
        "for",
        "from",
        "how",
        "i",
        "in",
        "is",
        "it",
        "of",
        "on",
        "or",
        "should",
        "the",
        "to",
        "use",
        "using",
        "was",
        "what",
        "when",
        "where",
        "which",
        "who",
        "with",
        "would",
        "you",
        "your",
    ]
)
FILTERS = {
    "techniques": {"category", "outcome", "source", "citation"},
    "leads": {"source", "citation", "technique"},
    "sources": {"category", "source_kind", "stage", "topic", "technique"},
    "cases": {"outcome", "technique"},
    "guides": set(),
}


def terms(q):
    tokens = re.findall(r"[^\W_]+(?:[._/-][^\W_]+)*", q.casefold())
    words = [t for t in tokens if t not in STOP] or tokens
    return list(dict.fromkeys(words))[:40]


def number(s, default):
    try:
        return int(s)
    except (ValueError, TypeError):
        return default


def search(db, collection, params):
    where = ["e.collection=?"]
    values = [collection]
    if collection == "sources" and params.get("kind") not in (None, "external"):
        # Only external references are part of the public source ledger.
        where.append("0")
    for field in sorted(FILTERS[collection]):
        value = params.get(field)
        if not value:
            continue
        if field == "source":
            link = urlsplit(value)
            if link.hostname in {
                "old.reddit.com",
                "www.reddit.com",
                "reddit.com",
                "m.reddit.com",
                "redd.it",
            }:
                post = re.search(
                    r"/comments/([a-z0-9]+)(?:/|$)", link.path, re.IGNORECASE
                )
                if post:
                    value = "reddit:" + post[1].lower()
                elif link.hostname == "redd.it":
                    value = "reddit:" + link.path.strip("/").lower()
            hit = db.execute(
                "SELECT source FROM alias WHERE reference=?", (value,)
            ).fetchone()
            value = hit[0] if hit else value
        where.append("e.rowid IN (SELECT entry FROM facet WHERE field=? AND value=?)")
        values.extend([field, value])
    if "min_score" in params and collection in ("techniques", "leads"):
        where.append("e.score>=?")
        values.append(max(0, min(11, number(params["min_score"], 0))))

    q = params.get("q", "")
    words = terms(q)
    requested = params.get("match", "auto")
    ranked = words and requested != "literal"
    mode = (
        ("any" if requested == "any" else "all")
        if ranked
        else ("literal" if q else "none")
    )
    table = "entry e"
    if ranked:
        table += " JOIN search ON search.rowid=e.rowid"
        where.append("search MATCH ?")
    elif q:
        where.append("instr(e.text,?)>0")
        values.append(q.casefold())
    clause = " FROM " + table + " WHERE " + " AND ".join(where)
    while True:
        args = values.copy()
        if ranked:
            op = " OR " if mode == "any" else " AND "
            args.append(op.join(f'"{term}"' for term in words))
        count = db.execute("SELECT count(*)" + clause, args).fetchone()[0]
        if count or mode != "all" or requested == "all" or len(words) < 2:
            break
        mode = "any"
    default = "relevance" if q else ("count" if collection == "sources" else "name")
    sorts = {
        "name": "",
        "category": "json_extract(e.metadata,'$.category'), ",
        "source": "e.links DESC, ",
        "count": "e.links DESC, ",
        "score": "e.score DESC, ",
        "reproducibility": "e.checks DESC, e.score DESC, ",
        "relevance": "bm25(search,8,5,2,1), " if ranked else "",
    }
    sort = params.get("sort", default)
    order = sorts.get(sort, sorts[default]) + "e.name COLLATE NOCASE, e.id"
    if sort == "relevance" and q:
        # A copied ID or title should resolve before passing references to it.
        order = (
            "(e.id = ? COLLATE NOCASE) DESC, (e.name = ? COLLATE NOCASE) DESC, " + order
        )
        args.extend(("-".join(q.split()), q))
    limit = min(100, max(1, number(params.get("limit"), 24) or 24))
    offset = max(0, number(params.get("offset"), 0))
    if offset > 2**53 - 1:
        offset = 0
    sql = "SELECT e.metadata" + clause + " ORDER BY " + order + " LIMIT ? OFFSET ?"
    rows = db.execute(sql, [*args, limit, offset])
    return {"total": count, "match": mode, "items": [json.loads(r[0]) for r in rows]}


def dispatch(db, path, params):
    parts = path.rstrip("/").split("/")
    if parts[:2] != ["", "api"]:
        return 404, {"error": "Unknown API endpoint"}
    if len(parts) == 2 or parts[2:] == ["meta"]:
        compact = params.get("include_sources", "").lower() in ("false", "0")
        meta = db.execute(
            "SELECT data FROM meta WHERE compact=?", (compact,)
        ).fetchone()
        return 200, json.loads(meta[0])
    if len(parts) not in (3, 4) or parts[2] not in COLLECTIONS:
        return 404, {"error": "Unknown API endpoint"}
    collection = parts[2]
    if len(parts) == 3:
        return 200, search(db, collection, params)
    key = parts[3]
    if collection == "sources":
        alias = db.execute(
            "SELECT source FROM alias WHERE reference=?", (key,)
        ).fetchone()
        if alias:
            key = alias[0]
    row = db.execute(
        "SELECT details FROM entry WHERE collection=? AND id=?", (collection, key)
    ).fetchone()
    if not row:
        return 404, {"error": "Entry not found"}
    return 200, json.loads(row[0])


def application(environ, start_response):
    from http import HTTPStatus

    method = environ["REQUEST_METHOD"]
    headers = [
        ("Content-Type", "application/json; charset=utf-8"),
        ("Access-Control-Allow-Origin", "*"),
        ("Cache-Control", "no-cache"),
    ]
    if method not in ("GET", "HEAD"):
        headers.append(("Allow", "GET, HEAD"))
        status, data = 405, {"error": "Read-only API"}
    else:
        try:
            query = environ.get("QUERY_STRING", "")
            if len(query) > 8192:
                raise ValueError
            params = {
                k: v[0].strip() for k, v in parse_qs(query, max_num_fields=32).items()
            }
            uri = CATALOG.resolve().as_uri() + "?mode=ro&immutable=1"
            with closing(sqlite3.connect(uri, uri=True)) as db:
                status, data = dispatch(db, environ["PATH_INFO"], params)
        except ValueError:
            status, data = 400, {"error": "Invalid query"}
        except sqlite3.Error:
            status, data = 503, {"error": "Catalog unavailable"}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()
    headers.append(("Content-Length", str(len(payload))))
    start_response(f"{status} {HTTPStatus(status).phrase}", headers)
    return [] if method == "HEAD" else [payload]


if __name__ == "__main__":
    from wsgiref.simple_server import make_server

    def local(environ, start_response):
        if environ["PATH_INFO"] in ("/", "/index.html") and environ[
            "REQUEST_METHOD"
        ] in ("GET", "HEAD"):
            page = (HERE / "dist/index.html").read_bytes()
            start_response(
                "200 OK",
                [
                    ("Content-Type", "text/html; charset=utf-8"),
                    ("Content-Length", str(len(page))),
                ],
            )
            return [] if environ["REQUEST_METHOD"] == "HEAD" else [page]
        return application(environ, start_response)

    if not CATALOG.is_file():
        raise SystemExit("Build the catalog with python3 browser/build.py first.")
    with make_server("localhost", int(os.environ.get("PORT", "4175")), local) as app:
        print(f"Trading research techniques at http://localhost:{app.server_port}/")
        app.serve_forever()
