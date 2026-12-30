"""Task contracts and independent test vectors. The first vector in each task is public."""

from typing import NamedTuple


class Task(NamedTuple):
    technique: str
    title: str
    contract: str
    vectors: list  # Each pair holds positional arguments and an expected value.


TASKS = {
    "invisible_exit": Task(
        "execution/broker-query-failure",
        "An accepted sale disappears",
        (
            "Events are check, timeout, empty, open, timer, rejected and filled. "
            "Start connected with no pending order. Liquidate a long once. "
            "Return the new sell quantity as a positive number "
            "after each event, or zero. A check may submit only if the broker is "
            "reachable, shares remain and no order is unresolved. Each submission reserves "
            "all shares immediately. A timeout makes the broker unreachable. A successful "
            "empty query or an open-order report restores connectivity. Neither an empty "
            "list nor expiry of a timer proves a reserved order failed. An open report "
            "confirms an existing order. Only rejected or filled resolves it. Fills are "
            "complete. Only check can submit. "
        ),
        [
            ([100, ["check", "empty", "check", "filled", "check"]], [100, 0, 0, 0, 0]),
            (
                [
                    8,
                    [
                        "check",
                        "timeout",
                        "check",
                        "empty",
                        "check",
                        "rejected",
                        "check",
                    ],
                ],
                [8, 0, 0, 0, 0, 0, 8],
            ),
            (
                [5, ["timeout", "check", "empty", "check", "filled", "check"]],
                [0, 0, 0, 5, 0, 0],
            ),
            ([11, ["open", "check", "rejected", "check", "check"]], [0, 0, 0, 11, 0]),
            ([42, ["check", "timer", "timer", "empty", "check"]], [42, 0, 0, 0, 0]),
        ],
    ),
    "fill_lag": Task(
        "execution/partial-fills",
        "Execution reports lead the holdings snapshot",
        (
            "One order sells the entire starting position. Each observation gives reported "
            "shares held, the cumulative units sold already reflected in that snapshot, an "
            "absolute cumulative fill report and a boolean indicating confirmed "
            "cancellation. Reports can repeat or arrive late. No trade corrections or "
            "other account changes occur. Return [newly known filled units, additional "
            "sale needed to reach zero] after each observation. Both quantities are "
            "nonnegative. Treat both feeds as evidence of completed fills. Still-working "
            "remainders count toward the exit until cancellation. Additional sales are "
            "diagnostics only and never submitted. "
        ),
        [
            (
                [
                    100,
                    [
                        [100, 0, 40, False],
                        [100, 0, 40, False],
                        [100, 0, 75, False],
                        [25, 75, 75, True],
                    ],
                ],
                [[40, 0], [0, 0], [35, 0], [0, 25]],
            ),
            ([10, [[10, 0, 10, False], [0, 10, 2, False]]], [[10, 0], [0, 0]]),
            ([90, [[70, 20, 50, True]]], [[50, 40]]),
            ([11, [[5, 6, 1, False], [5, 6, 3, True]]], [[6, 0], [0, 5]]),
            ([12, [[12, 0, 0, True]]], [[0, 12]]),
        ],
    ),
    "cash_release": Task(
        "execution/deferred-rebalance",
        "A pending sale funds a purchase",
        (
            "Start with cash, an unfilled purchase target in shares and a pending reserve "
            "sale worth sale dollars. A sale event credits the specified dollars from that "
            "order. A cancel event removes all its remaining proceeds. Both leave the "
            "purchase deferred. On each buy event, its value is the current positive price "
            "per share. Buy as many whole shares as possible toward the remaining target, "
            "paying immediately with confirmed cash. Return [cash, target shares still "
            "needed, pending proceeds] after every event. Inputs are valid and fees are "
            "zero. "
        ),
        [
            (
                [
                    4000,
                    300,
                    30000,
                    [["buy", 100], ["sale", 5000], ["buy", 125], ["cancel", 0]],
                ],
                [[0, 260, 30000], [5000, 260, 25000], [0, 220, 25000], [0, 220, 0]],
            ),
            (
                [7, 3, 30, [["buy", 8], ["sale", 30], ["buy", 10], ["buy", 10]]],
                [[7, 3, 30], [37, 3, 0], [7, 0, 0], [7, 0, 0]],
            ),
            ([10, 4, 20, [["cancel", 0], ["buy", 3]]], [[10, 4, 0], [1, 1, 0]]),
            (
                [
                    0,
                    7,
                    35,
                    [["sale", 10], ["buy", 5], ["buy", 5], ["sale", 25], ["buy", 5]],
                ],
                [[10, 7, 25], [0, 5, 25], [0, 5, 25], [25, 5, 0], [0, 0, 0]],
            ),
        ],
    ),
    "emergency_cap": Task(
        "execution/risk-cuts",
        "A protective cap initiates a trade",
        (
            "A symmetric absolute share limit remains active after conflicting entry "
            "orders have been canceled. Each snapshot contains the signed confirmed "
            "holding and the signed remainder of an existing protective order, if any. "
            "That order reduces the position without crossing zero. Return a signed "
            "additional order after each snapshot. A reduction may not increase exposure, "
            "cross zero or reverse an existing reduction. Positive orders buy, negative "
            "orders sell. Ignore routine trade-size floors. The snapshots already include "
            "all earlier changes. "
        ),
        [
            ([150, [[0, 0], [190, 0], [190, -40], [150, 0]]], [0, -40, 0, 0]),
            ([12, [[-19, 0], [-19, 3], [-6, 0]]], [7, 4, 0]),
            ([10, [[14, -7], [-15, 8], [9, 0]]], [0, 0, 0]),
            ([0, [[1, 0], [-2, 1], [0, 0]]], [-1, 1, 0]),
        ],
    ),
    "owner_exit": Task(
        "execution/symbol-ownership",
        "A restart assigns net shares to the wrong strategy",
        (
            "Restore two strategy ledgers from signed confirmed quantities by symbol. "
            "Broker holdings are net and omit zeros. Missing entries in each mapping mean "
            "zero. Working orders belong only to the intraday strategy and already reduce "
            "its position. Verify the sum of both owners against the broker for every "
            "symbol before trading. Return null (Python None) for any discrepancy. "
            "Otherwise return a dictionary of nonzero additional signed orders that "
            "flatten only the intraday owner while accounting for its pending exits. "
        ),
        [
            ([{"A": 100}, {"A": -100}, {}, {}], {"A": 100}),
            ([{"A": 100}, {"A": -80}, {"A": 20}, {"A": 30}], {"A": 50}),
            ([{"B": 3}, {}, {}, {}], None),
            ([{"A": 60}, {"A": -60, "B": 5}, {"B": 5}, {"A": 60, "B": -1}], {"B": -4}),
            ([{}, {}, {"X": 8}, {}], None),
        ],
    ),
    "monthly_selection": Task(
        "data/universe-quorum",
        "An incomplete selection liquidates the basket",
        (
            "Each response gives month, number of valid histories and a ranked list of "
            "winners. Months are chronological. A restart reuses the same durable "
            "selection and month. An incomplete response has fewer than minimum histories "
            "and must not finalize the month. Commit the first complete response in each "
            "month, including an empty result. Ignore subsequent responses that month. "
            "Return [current ordered basket, committed month or null] for each response. "
        ),
        [
            (
                [["A", "B"], 10, [[1, 4, []], [1, 10, ["C"]]]],
                [[["A", "B"], None], [["C"], 1]],
            ),
            ([["X"], 2, [[3, 2, []], [3, 3, ["Y"]]]], [[[], 3], [[], 3]]),
            (
                [[], 4, [[2, 5, ["B", "A"]], [3, 2, ["C"]], [3, 4, []]]],
                [[["B", "A"], 2], [["B", "A"], 2], [[], 3]],
            ),
            ([["A"], 2, [[1, 0, []], [2, 1, ["X"]]]], [[["A"], None], [["A"], None]]),
        ],
    ),
    "retry_budget": Task(
        "execution/protective-retries",
        "Duplicate rejection messages exhaust an exit budget",
        (
            "Each terminal report contains a protective instruction ID, an attempt ID "
            "local to that instruction and a status of rejected or canceled. The same "
            "report may arrive more than once. Only distinct rejected attempts consume "
            "budget. Cancellations are intentional. After each report return how many "
            "rejections remain before the named instruction reaches its limit, floored at "
            "zero. A new instruction has an independent budget even for the same symbol. "
        ),
        [
            (
                [
                    3,
                    [
                        ["trim", 1, "rejected"],
                        ["trim", 1, "rejected"],
                        ["trim", 2, "canceled"],
                    ],
                ],
                [2, 2, 2],
            ),
            (
                [
                    2,
                    [
                        ["A", 1, "rejected"],
                        ["B", 1, "rejected"],
                        ["A", 2, "rejected"],
                        ["B", 1, "rejected"],
                    ],
                ],
                [1, 1, 0, 1],
            ),
            (
                [1, [["A", 5, "rejected"], ["A", 9, "rejected"], ["B", 9, "canceled"]]],
                [0, 0, 1],
            ),
            (
                [4, [["A", 1, "rejected"], ["A", 2, "rejected"], ["A", 1, "rejected"]]],
                [3, 2, 2],
            ),
        ],
    ),
    "gross_bound": Task(
        "execution/pending-exposure",
        "Netting hides the largest possible exposure",
        (
            "Each instrument row contains signed shares held, a positive price and a list "
            "of independently executable signed working quantities. A positive quantity "
            "buys. Any subset of the orders may fill before the next check. After "
            "incorporating each successive instrument row, return the maximum simultaneous "
            "gross value across instruments added so far. Prices stay fixed. Return one "
            "integer dollar value per prefix. Handle thousands of orders without "
            "enumerating subsets. "
        ),
        [
            ([[[100, 10, [30, -30]], [0, 20, [5, -3]]]], [1300, 1400]),
            ([[[-9, 8, [4, -3]], [10, 9, [-40]]]], [96, 366]),
            ([[[5, 10, [-4]], [7, 3, []]]], [50, 71]),
            ([[[0, 1, [-3, -5, 4, 4]], [3, 4, [1, 2]]]], [8, 32]),
        ],
    ),
    "split_rebase": Task(
        "execution/split-open-orders",
        "A split changes working quantity twice",
        (
            "Process split notices in arrival order. Each contains an action ID, numerator "
            "and denominator of new shares per old share. A repeated ID is the same notice "
            "even if other actions intervened. The broker keeps the existing order and "
            "adjusts its total and cumulative fill to the new unit. All conversions are "
            "exact whole shares. Return [signed holdings, signed order total, signed "
            "remaining quantity] after each notice. Holdings already reflect fills. "
        ),
        [
            (
                [60, -100, -40, [["A", 1, 2], ["A", 1, 2]]],
                [[30, -50, -30], [30, -50, -30]],
            ),
            (
                [8, 20, 8, [["A", 2, 1], ["B", 2, 1], ["A", 2, 1]]],
                [[16, 40, 24], [32, 80, 48], [32, 80, 48]],
            ),
            ([-12, 24, 12, [["C", 3, 2]]], [[-18, 36, 18]]),
            ([15, -15, 0, [["D", 1, 3], ["E", 3, 1]]], [[5, -5, -5], [15, -15, -15]]),
        ],
    ),
    "amendment": Task(
        "execution/amended-order-remainder",
        "A quantity edit invents executions",
        (
            "An existing order has a signed lifetime total and signed cumulative fills. "
            "Updates contain the revised signed total, then the authoritative signed "
            "cumulative fill in current units, or null for a size-only amendment with no "
            "change of units or executions. A ticket with a supplied fill can include a "
            "unit conversion. Return the signed outstanding remainder after each update. A "
            "valid total never falls below executed magnitude. "
        ),
        [
            ([-100, -40, [[-150, None], [-150, -55]]], [-110, -95]),
            ([100, 40, [[50, None], [50, 20], [80, None]]], [10, 30, 60]),
            ([-50, -10, [[-50, -25], [-30, None], [-30, -30]]], [-25, -5, 0]),
            ([20, 0, [[25, None], [25, 0], [10, 2]]], [25, 25, 8]),
        ],
    ),
    "proxy_entry": Task(
        "execution/execution-instrument-freshness",
        "A benchmark opens a trade in a stale proxy",
        (
            "At minute now, process independent entry signals. Each row gives signal bar "
            "end, execution instrument bar end, execution instrument price and whether its "
            "bar was copied forward. Both instruments use this session’s minute clock. "
            "Missing timestamps are null. Both observations must be available at or before "
            "now and at most max_age minutes old inclusive. The execution price must be "
            "positive and its bar must be real. Return one boolean permission per row. "
        ),
        [
            ([600, 15, [[599, 550, 35, False], [599, 599, 35, False]]], [False, True]),
            (
                [20, 5, [[15, 15, 1, False], [20, 14, 10, False], [20, 21, 3, False]]],
                [True, False, False],
            ),
            (
                [
                    60,
                    1,
                    [
                        [60, None, 5, False],
                        [None, 60, 1, False],
                        [60, 60, 1, True],
                        [60, 60, 0, False],
                    ],
                ],
                [False, False, False, False],
            ),
            (
                [60, 0, [[60, 60, 1, False], [59, 60, 10, False], [60, 59, 10, False]]],
                [True, False, False],
            ),
        ],
    ),
    "risk_release": Task(
        "execution/risk-release",
        "An incomplete recovery lifts a risk limit",
        (
            "Restore a saved exposure limit between 0 and 100 percent inclusive. Each "
            "observation gives a count of usable historical closes, a flag that the latest "
            "required close is present and a recovery confirmation. Release the limit to "
            "100 only after all three checks pass together. Until then keep the saved "
            "limit. Once released it remains released. Return the active percentage after "
            "each observation. "
        ),
        [
            (
                [15, 200, [[199, True, True], [200, False, True], [200, True, True]]],
                [15, 15, 100],
            ),
            (
                [0, 3, [[0, False, False], [3, True, False], [4, True, True]]],
                [0, 0, 100],
            ),
            ([45, 1, [[1, True, True], [0, False, False]]], [100, 100]),
            ([8, 2, [[2, True, False], [1, True, True], [2, False, True]]], [8, 8, 8]),
        ],
    ),
    "resale_limit": Task(
        "execution/durable-resale-restrictions",
        "A session reset releases unsettled units",
        (
            "The initial long position is unrestricted. Process chronological triples "
            "[session, added shares, release session]. A zero purchase is a check only. "
            "Release sessions have already been computed using the settlement calendar and "
            "are strictly later than the purchase. Every newly purchased unit is locked "
            "until the beginning of its release session. Multiple purchases can share a "
            "date. Return the saleable quantity after each event. The checks never sell "
            "any units. "
        ),
        [
            ([10, [[1, 80, 3], [2, 0, 0], [3, 0, 0]]], [10, 10, 90]),
            (
                [0, [[5, 4, 8], [5, 2, 8], [6, 3, 9], [8, 0, 0], [9, 0, 0]]],
                [0, 0, 0, 6, 9],
            ),
            ([8, [[1, 3, 2], [2, 1, 4], [2, 0, 0], [6, 5, 7]]], [8, 11, 11, 12]),
            ([6, [[0, 0, 0], [5, 1, 9], [8, 4, 9]]], [6, 6, 6]),
        ],
    ),
    "reversal": Task(
        "execution/short-covers",
        "A reversal opens the next position before covering",
        (
            "Target a signed holding. Each snapshot gives signed confirmed units, a flag "
            "for any unresolved order or unposted fill, and permission to open or expand "
            "risk. Return the next signed order for each snapshot. Wait while an earlier "
            "order is unresolved. When signs differ, close to zero first, then require a "
            "later flat snapshot to open the new side. Reductions are always allowed and "
            "must not overshoot. A rejected order may be retried once its status is "
            "resolved. Snapshots include the effects of earlier attempts. "
        ),
        [
            (
                [-50, [[100, False, True], [40, True, True], [0, False, True]]],
                [-100, 0, -50],
            ),
            (
                [
                    25,
                    [
                        [-8, False, False],
                        [-8, False, True],
                        [0, False, False],
                        [0, False, True],
                    ],
                ],
                [8, 8, 0, 25],
            ),
            (
                [-6, [[-10, False, False], [-2, False, False], [-2, False, True]]],
                [4, 0, -4],
            ),
            (
                [0, [[-10, True, False], [-6, False, False], [7, False, False]]],
                [0, 6, -7],
            ),
        ],
    ),
    "close_book": Task(
        "validation/session-finalization",
        "An overnight report changes the wrong close",
        (
            "Reconstruct the final statement after receiving all execution reports. Each "
            "row gives a unique fill ID, execution minute, delivery minute, signed units, "
            "execution price and fee. Repeated IDs denote identical executions and may "
            "have a different delivery time. Use the date-spanning integer minute clock "
            "and include executions through cutoff inclusive. Return [closing cash, signed "
            "holdings, closing equity] at the supplied closing mark. All monetary values "
            "are integer cents. The inputs already exclude any earlier-session executions. "
        ),
        [
            ([10000, 0, 960, 990, [[1, 959, 2010, 5, 1000, 5]]], [4995, 5, 9945]),
            (
                [
                    10,
                    4,
                    960,
                    110,
                    [
                        [1, 960, 961, -2, 105, 1],
                        [1, 960, 980, -2, 105, 1],
                        [2, 961, 962, 2, 110, 1],
                    ],
                ],
                [219, 2, 439],
            ),
            (
                [100, 1, 10, 150, [[3, 8, 11, -2, 160, 2], [2, 7, 8, 3, 120, 1]]],
                [57, 2, 357],
            ),
            ([105, 1, 60, 10, [[3, 61, 61, -1, 2, 2]]], [105, 1, 115]),
        ],
    ),
}
