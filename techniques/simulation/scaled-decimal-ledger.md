# Accelerating decimal accounting with scaled integers

Represent each decimal ledger value by a signed integer `m` and a nonnegative scale `s`, with value `m × 10^(−s)`. Parse decimal text directly when possible. If the interface supplies binary floats, use the same conversion policy as the reference ledger before entering the fast path.

- For addition or subtraction, choose the larger input scale and multiply the smaller-scale mantissa by the required power of ten.
- For multiplication, multiply the two mantissas and add their scales.
- For division at output scale `d`, divide `m1 × 10^(s2 + d)` by `m2 × 10^s1` and round the signed result once using the declared rule. Reject a zero divisor.

Check every intermediate, including powers of ten and alignment, for overflow. On failure, restart the operation from the original operands in wider or arbitrary-precision arithmetic. Apply the reference precision limit at its specified boundary. Never store a wrapped intermediate. Strip trailing zeros only if scale is not part of the output contract.

## A debit with fractional cents

Suppose a purchase of 355 shares at $214.9467 costs $76,306.0785. A $1.775 fee adds 17,750 to the trade mantissa of 763,060,785 at scale four. The debit is $76,307.8535 and $100,000 leaves $23,692.1465. Rounding the unit price to cents before multiplication would increase the debit by $1.1715.

Compare intermediate values with a high-precision reference for tiny fees, negative sales, exact cancellation and both signs of a halfway rounding case. Force alignment overflow even when the final difference fits. Check the entire cash sequence after repeated purchases and sales.

## Research value

2 + 2 + 1 + 0 — A rounding convention at each operation can decide whether the next order is affordable.

## Project evidence

- [Accelerating decimal accounting with scaled integers](../../cases/study-scaled-decimal-ledger.md)

## Related techniques

- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
- [Replaying lot selection across accounting periods](../tax/lot-replay.md)
