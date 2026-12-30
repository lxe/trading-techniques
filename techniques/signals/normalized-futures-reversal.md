# Ranking short-term reversals across futures markets

A short-term futures reversal bets that an unusually large move will partially unwind. Compare moves relative to each market’s own normal volatility. First rank markets, then determine position sizes independently of the ranking score.

## Example weekly implementation

After the week’s final settlements arrive, compute a five-session compounded return and the sample standard deviation of the last twenty daily simple returns. Use only continuous sequences of valid same-contract price changes, chaining the daily returns across any roll. Divide the five-session move by the daily deviation times √5. Exclude zero-volatility histories.

Require at least six markets. Buy the three lowest scores and sell the three highest. Break ties by instrument ID. Allocate half the gross budget per side in proportion to each member's inverse daily volatility. For contracts quoted in the account currency, divide the absolute target notional by the latest known price times the multiplier. Round down to a whole contract, apply the intended sign and submit at the next opening opportunity. Record the resulting gross and net exposure after lot rounding.

## Why a smaller move can rank first

A currency contract down 1.4% with 0.4% daily volatility scores −1.57. An energy contract down 4% with 2% daily volatility scores −0.89. Although the energy contract fell further in percentage terms, the currency move is more unusual relative to its own history. A ranker based on unscaled returns would choose a different long. Compare both rankings before applying inverse volatility weights.

Several Treasury maturities may all occupy the same tail. Four positions can then represent a single rates bet. A contract crossing an expiry boundary can exhibit an apparent shock unrelated to tradable returns, and a genuine repricing can persist even when a standardized move looks extreme.

Require a valid return chain across contract changes. Compare weekly entry with five staggered subportfolios, charging each its actual turnover. Test a variant that excludes reversals into new sixty-session highs or lows. Report how often the exclusion changes membership and recompute results with each asset family omitted.

## Research value

1 + 2 + 1 + 1 — Contract scale and roll treatment materially change cross-market reversal ranks.

## Method reference

- [quantpedia.com · short term reversal with futures](https://quantpedia.com/strategies/short-term-reversal-with-futures/)

## Project evidence

- [Ranking short-term reversals across futures markets](../../cases/study-normalized-futures-reversal.md)

## Related techniques

- [Keeping futures signals on identifiable contracts](../data/contract-identity.md)
- [Removing assets and shifting rebalance days](../validation/universe-ablations.md)
