"""Replay the simulator guide against four hand-calculated event streams in cents."""

from itertools import zip_longest

# Seconds after 09:31:00, event, price in cents, displayed size.
EVENTS = (
    (2, "decide", None, 0),
    (3, "bar", 10105, 0),
    (3, "decide", None, 0),
    (4, "ask", 10110, 4),
    (5, "decide", None, 0),
    (6, "ask", 10115, 6),
    (7, "mark", 10100, 0),
    (60, "exit", None, 0),
    (61, "bid", 10095, 10),
    (61, "mark", 10095, 0),
)

REFERENCE = {
    "observations": [(2, None), (3, 10105), (5, 10105), (60, 10105)],
    "targets": [(3, 10, 10), (5, 10, 0), (60, 0, -10)],  # time, target, new order
    "fills": [  # time, quantity, price, fee, working remainder, holdings, cash
        (4, 4, 10110, 4, 6, 4, 159556),
        (6, 6, 10115, 6, 0, 10, 98860),
        (61, -10, 10095, 10, 0, 0, 199800),
    ],
    "balances": [(7, 98860, 10, 199860), (61, 199800, 0, 199800)],
}


def replay(events, fee_per_share=1):
    trace = {name: [] for name in REFERENCE}
    cash, shares, working, close = 200000, 0, 0, None
    for time, kind, price, size in events:
        if kind == "bar":
            close = price
        elif kind in ("decide", "exit"):
            trace["observations"].append((time, close))
            if kind == "decide" and close is None:
                continue
            target = 0 if kind == "exit" else (10 if close > 10100 else 0)
            order = 0 if working else target - shares
            working += order
            trace["targets"].append((time, target, order))
        elif kind in ("ask", "bid"):
            side = 1 if kind == "ask" else -1
            if working * side <= 0:
                continue
            quantity = side * min(size, abs(working))
            fee = abs(quantity) * fee_per_share
            cash -= quantity * price + fee
            shares += quantity
            working -= quantity
            trace["fills"].append((time, quantity, price, fee, working, shares, cash))
        elif kind == "mark":
            trace["balances"].append((time, cash, shares, cash + shares * price))
        else:
            raise ValueError(kind)
    return trace


def first_differences(expected, actual):
    differences = {}
    for name, rows in expected.items():
        if not rows:
            raise ValueError(f"Empty reference stream: {name}")
        for i, (left, right) in enumerate(zip_longest(rows, actual[name]), 1):
            if left != right:
                differences[name] = (i, left, right)
                break
    return differences


def check():
    good = replay(EVENTS)
    differences = first_differences(REFERENCE, good)
    if differences:
        raise ValueError(differences)
    print("Matched", {k: len(v) for k, v in good.items()})
    # Negative controls isolate where each error becomes observable.
    no_fees = replay(EVENTS, fee_per_share=0)
    late = replay(
        sorted(
            ((4 if k == "bar" else t, k, p, n) for t, k, p, n in EVENTS),
            key=lambda event: event[0],
        )
    )
    truncated = {**good, "balances": good["balances"][:-1]}
    for label, trace, expected in [
        ("ignored fees", no_fees, {"fills": 1, "balances": 1}),
        (
            "late delivery",
            late,
            {"observations": 2, "targets": 1, "fills": 1, "balances": 1},
        ),
        ("missing close", truncated, {"balances": 2}),
    ]:
        mismatch = first_differences(REFERENCE, trace)
        if {k: v[0] for k, v in mismatch.items()} != expected:
            raise ValueError((label, mismatch))
        print(label, mismatch)


if __name__ == "__main__":
    check()
