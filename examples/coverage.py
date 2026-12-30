"""Flag a silent component in the four published portfolio summaries."""

from typing import NamedTuple


class Summary(NamedTuple):
    fills: int
    entries: int
    exits: int


WINDOWS = {
    ("original", "2008–2014"): Summary(3480, 0, 0),
    ("original", "2015–2026"): Summary(10089, 849, 849),
    ("revised", "2008–2014"): Summary(4615, 543, 543),
    ("revised", "2015–2026"): Summary(10089, 849, 849),
}


def classify(row, *, enabled, missing_minutes=False):
    if not enabled:
        if row.entries or row.exits:
            raise ValueError("Disabled component changed position")
        return "disabled by design"
    if missing_minutes:
        return "incomplete inputs"
    if not (row.entries or row.exits):
        return "inspect decisions and input coverage"
    return "participated"


def check():
    for (version, window), row in WINDOWS.items():
        print(version, window, row, classify(row, enabled=True))
    silent = WINDOWS["original", "2008–2014"]
    # Missing data was identified by a separate review, never inferred from silence.
    if (
        not silent.fills
        or classify(silent, enabled=True) != "inspect decisions and input coverage"
    ):
        raise ValueError("Portfolio fills masked a silent component")
    if classify(silent, enabled=True, missing_minutes=True) != "incomplete inputs":
        raise ValueError("Known gap ignored")
    if classify(silent, enabled=False) != "disabled by design":
        raise ValueError("Unexpected activity in daily-only control")
    if classify(WINDOWS["revised", "2008–2014"], enabled=True) != "participated":
        raise ValueError("Expected intraday participation after revision")
    if WINDOWS["original", "2015–2026"] != WINDOWS["revised", "2015–2026"]:
        raise ValueError("Comparison window counts changed")


if __name__ == "__main__":
    check()
