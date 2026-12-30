"""Check the late-crawl boundary. Optionally verify the two pinned source files."""

import argparse
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from urllib.request import urlopen

ROOT = "https://raw.githubusercontent.com/QuantConnect/Lean.DataSource.Tiingo/a6952abc44170b22211e337f2e02300af0faf775/"
FILES = {
    "DataProcessing/TiingoNewsConverter.cs": (
        "bcd35d7eb5049e9c052a73b3132540083d306e619ceccddf849aa90659a303ab",
        (45, 118, 119, 123),
    ),
    "DataQueueHandlers/TiingoNewsDataQueueHandler.cs": (
        "81da1edba9c4e4bec14020d5fb07d57f3f14ce075c45a378578b3d8453e02e72",
        (82, 98),
    ),
}


def review_sources():
    for name, (expected, lines) in FILES.items():
        with urlopen(ROOT + name, timeout=20) as response:
            data = response.read()
        if sha256(data).hexdigest() != expected:
            raise ValueError(f"Recheck the upstream revision for {name}")
        print(name)
        for number in lines:
            print(number, data.decode().splitlines()[number - 1].strip())


def labels(publication, crawl):
    # Independent model of the two assignments, before polling and filtering.
    old = crawl - publication > timedelta(days=1)
    return (publication + timedelta(hours=1) if old else crawl), crawl


def check():
    monday = datetime(2024, 1, 8, 9, tzinfo=UTC)
    cutoff = monday + timedelta(days=1, hours=1)
    for seconds, early_seconds in [
        (86399, 0),
        (86400, 0),
        (86401, 82801),
        (51 * 3600, 50 * 3600),
    ]:
        history, live = labels(monday, monday + timedelta(seconds=seconds))
        if (live - history).total_seconds() != early_seconds:
            raise ValueError("Incorrect historical label")
        print(
            f"Crawl delay {seconds}s, historical label leads live by {early_seconds}s"
        )
    if not history <= cutoff < live:
        raise ValueError("The Tuesday decision should see only the historical item")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify-source",
        action="store_true",
        help="Download and check the pinned public C# files",
    )
    if parser.parse_args().verify_source:
        review_sources()
    check()
