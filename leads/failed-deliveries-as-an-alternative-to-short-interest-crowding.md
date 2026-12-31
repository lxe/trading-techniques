# Failed deliveries as an alternative to short-interest crowding

**Lead W047**

Persistent delivery failures might signal stock-specific pressure that ordinary short interest misses.

## Proposed rule

Delay each half-month release by 20 days after period end. Rank historical large stocks on dollar failures over three, six and twelve months. Compare the number of affected days and peak exposure. Keep outstanding quantities separate from newly failed transactions.

## Comparison

Neutralize size and sector effects separately. Compare against days to cover and an inverted ranking. Evaluate its contribution to an established stock ranking.

## Recorded result

The six-month score had rank correlation 0.291 with the existing short-interest signal. Portfolio return correlation reached 0.506. Adding it to the four-input cash model reduced 2022–2024 Sharpe from 0.86 to 0.59.

## Research value

2 + 2 + 1 + 1 — A distinct reporting process still delivered substantially overlapping exposure and weakened the combined strategy.

Reproducibility 1/2 — The matched stock spreads used 75 names per side, six basis points of execution cost and 60 basis points of annual borrow.

| Lookback | 2012–2016 Sharpe | Mid-2016 through 2024 Sharpe |
| --- | --- | --- |
| Three months | −0.52 | −0.30 |
| Six months | −0.82 | −0.05 |
| Twelve months | −0.39 | −0.13 |

## Related techniques

- [Dealer Treasury inventory and settlement failures](../techniques/signals/dealer-inventory-congestion.md)

## Related leads

- [Short interest measured in days of trading volume](short-interest-measured-in-days-of-trading-volume.md)
- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)

## Sources

- Informed Short Selling, Fails-to-Deliver, and Abnormal Returns · `src-4fce88ddfb0d`
- [SEC failures-to-deliver data archive](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data)
- Failures to deliver and market quality in the 2014 Fotak, Raman and Yadav study · `src-5d8defd6e76a`
- Failures to deliver and equity returns in the 2015 Autore, Boulton and Braga-Alves study · `src-d53aad12dbea`
