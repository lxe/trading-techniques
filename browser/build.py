"""Compile Markdown and reviewed research data into one self-contained browser."""

import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import catalog

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "browser/dist"

CATEGORIES = {
    "tax": "Tax simulation and lot accounting",
    "performance": "Simulator performance",
    "cloud": "Cloud runs and data mirroring",
    "swarm": "Research swarm operations",
    "corroboration": "Source discovery and independent checks",
    "optimization": "Backtest optimization",
    "design": "Experiment design",
    "validation": "Statistical validation and stress tests",
    "data": "Point-in-time data",
    "signals": "Signal construction",
    "portfolio": "Portfolio construction",
    "execution": "Execution and accounting",
    "simulation": "Simulation and recovery",
}
STATES = {
    "rejected": "Rejected under the tested conditions",
    "invalid": "Insufficient for the stated claim",
    "reversed": "An earlier decision was reversed",
    "mixed": "Tradeoffs or differing outcomes",
    "retained": "Kept by the project at this snapshot",
    "measured": "Descriptive measurement",
    "implemented": "Implementation inspected",
    "regression": "Regression case recorded",
    "provisional": "Work in progress",
}


KINDS = {
    "reddit": "Reddit",
    "paper": "Research papers",
    "data": "Data sources",
    "code": "Code",
    "documentation": "Documentation",
    "discussion": "Discussion",
}
STAGES = {
    "cited": "Cited in a research note or technique.",
    "consulted": "Encountered individually during research. Full review is unconfirmed.",
    "discovery": "Found in a list or search result. Individual review is unconfirmed.",
}


def key(url):
    if not url:
        return None
    parts = urlsplit(url)
    host = parts.hostname or ""
    require(
        parts.scheme == "https"
        and "." in host
        and host == parts.netloc
        and not host.endswith((".internal", ".local", ".lan", ".localhost"))
        and not host.replace(".", "").isdigit()
        and not parts.fragment
        and not re.search(r"[\\\s@]", unquote(url.replace("%20", "")))
        and "%20" not in parts.netloc + parts.query
        and not re.search(r"[\x00-\x1f\x7f]", unquote(url)),
        "Expected public HTTPS link",
    )
    if parts.query:
        accepted = {
            "papers.ssrn.com": r"abstract_id=\d+",
            "mesonet.agron.iastate.edu": r"pil=TCMAT[1-5]&fmt=text&limit=9999",
            "journals.plos.org": r"id=10[.]1371/journal[.]pone[.]\d+",
            "www.eia.gov": r"id=\d+",
            "www.treasurydirect.gov": r"format=json",
            "fred.stlouisfed.org": r"id=[A-Z0-9]+",
        }
        require(
            host in accepted and re.fullmatch(accepted[host], parts.query),
            "Unreviewed URL parameters",
        )
    hit = re.search(r"/comments/(\w+)", url)
    if hit and host in {"reddit.com", "www.reddit.com"}:
        return "reddit:" + hit[1]
    if url == "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS3MO":
        return "fred.stlouisfed.org/series/DGS3MO"
    return (
        parts.hostname.removeprefix("www.")
        + parts.path.rstrip("/")
        + ("?" + parts.query if parts.query and parts.query != "format=json" else "")
    )


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


LIMITS = {"nonobviousness": 4, "leverage": 3, "rediscovery": 2, "evidence": 1}


def score(record):
    for field, maximum in LIMITS.items():
        value = record[field]
        require(
            type(value) is int and 0 <= value <= maximum,
            f"{record['id']}: invalid {field}",
        )
    require(record["reason"].strip(), record["id"])
    record["score"] = sum(record[k] for k in LIMITS)


def unique_fields(pairs):
    values = dict(pairs)
    require(len(values) == len(pairs), "Duplicate JSON field")
    return values


def source_records():
    result = {}
    fields = {
        "id",
        "title",
        "kind",
        "url",
        "description",
        "topics",
        "stage",
        "applications",
    }
    ledger = ROOT / "sources/ledger.jsonl"
    for n, line in enumerate(ledger.read_text().splitlines(), 1):
        r = json.loads(line, object_pairs_hook=unique_fields)
        require(
            fields <= r.keys() <= fields | {"alternate_urls", "editions", "aliases"}
            and r["id"] not in result,
            f"Invalid or duplicate source on line {n}",
        )
        require(
            all(
                isinstance(r[k], str)
                for k in ("title", "id", "description", "kind", "stage")
            ),
            n,
        )
        require(r["url"] is None or isinstance(r["url"], str), n)
        require(
            isinstance(r["topics"], list)
            and all(isinstance(x, str) and x.strip() for x in r["topics"]),
            n,
        )
        require(
            isinstance(r["applications"], dict)
            and all(
                isinstance(x, str) and x.strip() for x in r["applications"].values()
            ),
            n,
        )
        for field in ("alternate_urls", "editions", "aliases"):
            links = r.setdefault(field, [])
            require(
                isinstance(links, list)
                and all(isinstance(v, str) and v for v in links),
                n,
            )
            require(len(links) == len(set(links)), n)
        result[r["id"]] = r
    return result


def rate(page, grade):
    value, _, check = grade.strip().partition("\n\n")
    points, reason = value.split(" — ", 1)
    page.update(reproducibility=0, check="")
    if check:
        match = re.fullmatch(r"Reproducibility ([12])/2 — (.+)", check, re.DOTALL)
        require(match and match[2].strip(), f"Invalid check in {page['path']}")
        page.update(reproducibility=int(match[1]), check=match[2])
        if page["reproducibility"] == 2:
            script = re.search(r"`python3 (examples/[a-z_/]+[.]py)(?: [^`]+)?`", check)
            require(script and (ROOT / script[1]).is_file(), page["path"])
    page.update(zip(LIMITS, map(int, points.split("+")), strict=True))
    page["reason"] = reason
    score(page)


def article(path):
    title, body = path.read_text().split("\n", 1)
    require(title.startswith("# ") and title[2:].strip() and body.strip(), path)
    require(
        not re.search(r"^## [^\n]+\n\s*(?=## |\Z)", body, re.MULTILINE),
        f"Empty section in {path}",
    )
    return {
        "id": path.stem,
        "path": path.relative_to(ROOT).as_posix(),
        "title": title[2:],
        "body": body.strip(),
    }


def technique(path, cases, lookup):
    page = article(path)
    category = path.parent.name
    require(category in CATEGORIES, path)
    body, meta = page["body"].rsplit("\n## Research value\n", 1)
    grade, tail = meta.strip().split("\n## ", 1)
    page.update(category=category, body=body.strip())
    rate(page, grade)
    method, tail = ("## " + tail).split("## Project evidence\n")
    evidence, related = tail.split("## Related techniques\n")
    page["cases"] = re.findall(r"\(\.\./\.\./cases/([\w-]+)\.md\)", evidence)
    page["related"] = re.findall(r"\(\.\./[\w-]+/([\w-]+)\.md\)", related)
    require(
        page["body"]
        and page["cases"]
        and page["related"]
        and page["id"] not in page["related"],
        path,
    )
    page["statuses"] = sorted({cases[k]["status"] for k in page["cases"]})
    page["reference"] = method.removeprefix("## Method reference\n").strip()
    page["sources"] = []
    for url in re.findall(r"\]\((https://[^\s]+)\)", method):
        source = lookup[key(url)]
        if source["id"] not in page["sources"]:
            page["sources"].append(source["id"])
            source["techniques"].append(page["id"])
    require(not method or page["sources"], path)
    return page


def leads_from_markdown(lookup):
    leads = {}
    by_file = {}
    for path in sorted(ROOT.glob("leads/*.md")):
        page = article(path)
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.stem), path)
        header, *parts = page.pop("body").split("\n## ")
        label, proposal = header.strip().split("\n\n", 1)
        match = re.fullmatch(r"\*\*Lead ([A-Z][A-Z0-9-]*)\*\*", label)
        require(match and match[1] not in leads and proposal.strip(), path)
        page.update(id=match[1], proposal=proposal.strip())
        by_file[path.name] = page["id"]
        sections = {}
        for part in parts:
            title, text = part.split("\n", 1)
            require(title not in sections and text.strip(), path)
            sections[title] = text.strip()
        page["rule"] = sections.pop("Proposed rule")
        page["test"] = sections.pop("Comparison")
        rate(page, sections.pop("Research value"))
        if page["evidence"]:
            page["outcome"] = sections.pop("Recorded result")
        elif "Evidence limitation" in sections:
            page["outcome"] = sections.pop("Evidence limitation")

        for title, field, pattern in (
            ("Project evidence", "cases", r"\.\./cases/([\w-]+)\.md"),
            (
                "Related techniques",
                "techniques",
                r"\.\./techniques/[\w-]+/([\w-]+)\.md",
            ),
            ("Related leads", "related", r"([\w-]+\.md)"),
            ("Sources", "sources", r"(https://[^\s]+)"),
        ):
            values = []
            for line in sections.pop(title, "").splitlines():
                link = re.fullmatch(r"- \[.+?\]\(" + pattern + r"\)", line)
                if field == "sources" and not link:
                    citation = re.fullmatch(r"- .+ · `(src-[a-f0-9]{12})`", line)
                    require(citation, path)
                    value = citation[1]
                else:
                    require(link, path)
                    value = (
                        lookup[key(link[1])]["id"] if field == "sources" else link[1]
                    )
                require(value not in values, path)
                values.append(value)
            page[field] = values
        require(
            not sections, f"Unknown or mismatched sections in {path}: {list(sections)}"
        )
        leads[page["id"]] = page

    for page in leads.values():
        page["related"] = [by_file[name] for name in page["related"]]
        require(page["id"] not in page["related"], page["id"])
    return dict(sorted(leads.items()))


def validate_links():
    for path in ROOT.rglob("*.md"):
        if DIST in path.parents:
            continue
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if link.startswith("https://"):
                key(link)
            else:
                dest = (path.parent / link.split("#")[0]).resolve()
                require(
                    dest.is_relative_to(ROOT) and dest.exists(),
                    f"Broken link in {path}: {link}",
                )


def library():
    for folder in (
        "examples",
        "techniques",
        "guides",
        "cases",
        "sources",
        "leads",
        "browser",
    ):
        directory = ROOT / folder
        require(
            directory.is_dir() and not directory.is_symlink(),
            f"Invalid directory: {folder}",
        )
        for path in directory.rglob("*"):
            require(not path.is_symlink(), "Unexpected symlink in library")
    cases = {}
    for path in sorted(ROOT.glob("cases/*.md")):
        page = article(path)
        status, body = page["body"].split("\n\n", 1)
        require(status.strip("*") in STATES and body.strip(), path)
        cases[path.stem] = {
            "title": page["title"],
            "status": status.strip("*"),
            "observation": body.strip(),
        }
    guides = {p.stem: article(p) for p in sorted(ROOT.glob("guides/*.md"))}
    refs = source_records()
    lookup = {}
    aliases = set()
    for k, r in refs.items():
        require(
            re.fullmatch("src-[a-f0-9]{12}", k)
            and r["stage"] in STAGES
            and r["kind"] in KINDS,
            k,
        )
        require(r["url"] or not r["alternate_urls"], k)
        for address in [r["url"], *r["alternate_urls"]]:
            if not address:
                continue
            url = key(address)
            require(url not in lookup, f"Duplicate URL for {k}")
            lookup[url] = r
        for alias in r["aliases"]:
            require(
                re.fullmatch(r"src-[a-f0-9]{12}", alias)
                and alias not in refs
                and alias not in aliases,
                k,
            )
            aliases.add(alias)
        for edition in r["editions"]:
            require(
                edition in refs and edition != k and k in refs[edition]["editions"], k
            )
        r.update(techniques=[], leads=[])
    pages = {}
    for path in sorted(ROOT.glob("techniques/*/*.md")):
        require(path.stem not in pages, path)
        pages[path.stem] = technique(path, cases, lookup)
    require(
        len(pages) == sum(1 for _ in (ROOT / "techniques").rglob("*.md")),
        "Put each technique in one category folder",
    )
    require(
        set(cases) == {c for p in pages.values() for c in p["cases"]}, "Orphan cases"
    )
    for k, p in pages.items():
        require(set(p["related"]) <= pages.keys(), k)
    for k, r in refs.items():
        require(
            r["applications"].keys() <= pages.keys() - set(r["techniques"])
            and all(s.strip() for s in r["applications"].values()),
            k,
        )
    leads = leads_from_markdown(lookup)
    for k, r in leads.items():
        for field, collection in [
            ("cases", cases),
            ("related", leads),
            ("sources", refs),
            ("techniques", pages),
        ]:
            require(set(r[field]) <= collection.keys(), k)
        for source in r["sources"]:
            refs[source]["leads"].append(k)
    require(
        {"optimizer", "scoring", "lead-scoring", "reproducibility", "bugs", "pitfalls"}
        <= guides.keys(),
        "Missing browser guide",
    )
    ids = [
        *pages,
        *aliases,
        *guides,
        *leads,
        *refs,
        "home",
        "techniques",
        "sources",
        "leads",
        "guides",
    ]
    require(
        len(set(ids)) == len(ids)
        and all(re.fullmatch("[a-zA-Z0-9-]+", k) for k in ids),
        "Duplicate or invalid routes",
    )
    validate_links()
    with (ROOT / "browser/generations.csv").open() as f:
        curves = list(csv.DictReader(f))
    require(
        curves
        and set(curves[0])
        == {
            "run",
            "arm",
            "generation",
            "tested",
            "offspring",
            "novel",
            "positive",
            "best_so_far",
            "leader",
            "next_exploration",
        },
        "Unexpected chart fields",
    )
    require(
        curves
        and all(
            re.fullmatch("run-[0-9]+", r["run"])
            and r["arm"] in {"ga", "random"}
            and r.keys() == curves[0].keys()
            and all(
                isinstance(x, str) and re.fullmatch(r"[-+0-9.eE]*", x)
                for k, x in r.items()
                if k not in {"arm", "run"}
            )
            for r in curves
        ),
        "Unexpected run labels",
    )
    return {
        "pages": pages,
        "cases": cases,
        "categories": CATEGORIES,
        "states": STATES,
        "sources": refs,
        "leads": leads,
        "guides": guides,
        "kinds": KINDS,
        "stages": STAGES,
        "curves": curves,
    }


def build(commit=None):
    if commit is not None:
        require(re.fullmatch("[a-f0-9]{40}", commit), "Invalid release commit")
    data = library()
    catalog.generate(data, commit)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    template = (ROOT / "browser/template.html").read_text()
    require(template.count("__LIBRARY__") == 1, "Invalid browser template")
    html = template.replace("__LIBRARY__", payload)
    DIST.mkdir(exist_ok=True)
    (DIST / "index.html").write_text(html)
    if commit:
        manifest = {
            key: len(data[key]) for key in ("cases", "leads", "sources", "guides")
        }
        manifest.update(commit=commit, techniques=len(data["pages"]))
        (DIST / "release.json").write_text(json.dumps(manifest) + "\n")
        for name in ("LICENSE", "NOTICE.md"):
            (DIST / (Path(name).stem + ".txt")).write_bytes((ROOT / name).read_bytes())
    else:
        (DIST / "release.json").unlink(missing_ok=True)
    print(
        f"{len(data['pages'])} techniques, {len(data['leads'])} leads, {len(data['sources'])} sources, {len(data['cases'])} cases, {len(data['guides'])} guides"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", help="Include a release manifest and notices")
    build(parser.parse_args().commit)
