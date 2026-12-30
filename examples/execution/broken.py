"""One defective execution routine per exercise. Inputs and expected behavior are in checks.py."""


def invisible_exit(shares, events):
    reachable, pending = True, False
    orders = []
    for event in events:
        if event == "timeout":
            reachable = False
        elif event in ("empty", "open"):
            reachable = True
            pending = event == "open"
        elif event == "rejected":
            pending = False
        elif event == "filled":
            shares, pending = 0, False
        submit = event == "check" and reachable and not pending
        orders.append(shares if submit else 0)
        if submit:
            pending = True
    return orders


def fill_lag(request, observations):
    known = 0
    result = []
    for held, reflected, reported, canceled in observations:
        previous = known
        known = max(known, reflected, reported)
        working = 0 if canceled else request - known
        available = held - working
        result.append([known - previous, max(0, available)])
    return result


def cash_release(cash, target, sale, events):
    result = []
    for event, amount in events:
        if event == "sale":
            cash += amount
            sale -= amount
        elif event == "cancel":
            sale = 0
        elif event == "buy":
            budget = cash + sale
            units = min(target, budget // amount)
            cash -= units * amount
            target -= units
        result.append([cash, target, sale])
    return result


def emergency_cap(limit, snapshots):
    orders = []
    for held, pending in snapshots:
        projected = held + pending
        target = limit if held >= 0 else -limit
        orders.append(target - projected)
    return orders


def owner_exit(core, intraday, broker, working):
    result = {}
    for symbol in broker:
        net = broker.get(symbol, 0)
        fast = intraday.get(symbol, 0)
        if core.get(symbol, 0) + fast != net:
            return None
        order = -fast - working.get(symbol, 0)
        if order:
            result[symbol] = order
    return result


def monthly_selection(held, minimum, responses):
    committed = None
    history = []
    for month, valid, winners in responses:
        if month != committed:
            held = winners if valid >= minimum else []
            committed = month
        history.append([held, committed])
    return history


def retry_budget(limit, reports):
    used = {}
    remaining = []
    for instruction, attempt, status in reports:
        if status == "rejected":
            used[instruction] = used.get(instruction, 0) + 1
        remaining.append(max(0, limit - used.get(instruction, 0)))
    return remaining


def gross_bound(positions):
    gross = 0
    history = []
    for held, price, orders in positions:
        projected = held + sum(orders)
        gross += abs(projected) * price
        history.append(gross)
    return history


def split_rebase(held, request, filled, actions):
    history = []
    for identity, numerator, denominator in actions:
        held = held * numerator // denominator
        request = request * numerator // denominator
        filled = filled * numerator // denominator
        history.append([held, request, request - filled])
    return history


def amendment(request, filled, updates):
    remaining = []
    for new_total, broker_fill in updates:
        if broker_fill is not None:
            filled = broker_fill
        elif new_total != request:
            filled = round(filled * new_total / request)
        request = new_total
        remaining.append(request - filled)
    return remaining


def proxy_entry(now, max_age, signals):
    results = []
    for signal, proxy, price, copied in signals:
        fresh = signal is not None and 0 <= now - signal <= max_age
        results.append(fresh and price > 0 and not copied)
    return results


def risk_release(saved_limit, needed, observations):
    limit = saved_limit or 100
    history = []
    for count, current, recovered in observations:
        if count >= needed and recovered:
            limit = 100
        history.append(limit)
    return history


def resale_limit(held, events):
    locked = 0
    previous = None
    result = []
    for session, added, release in events:
        if session != previous:
            locked = 0
        held += added
        locked += added
        previous = session
        result.append(held - locked)
    return result


def reversal(target, snapshots):
    orders = []
    for held, pending, allow in snapshots:
        delta = target - held
        if pending or (not allow and abs(target) > abs(held)):
            delta = 0
        orders.append(delta)
    return orders


def close_book(cash, held, cutoff, close, reports):
    seen = set()
    for identity, executed, delivered, units, price, fee in reports:
        if delivered <= cutoff and identity not in seen:
            seen.add(identity)
            cash -= units * price + fee
            held += units
    return [cash, held, cash + held * close]
