# Residual momentum and defensive stocks under a shared index hedge

**Lead W090**

Stock selection based on company-specific trends or low market risk could complement a portfolio ranked by capital returns, filing speed and short interest. A shared index position also changes how much financing the new allocation needs.

## Proposed rule

Use historical S&P 500 members. Rank summed SPY regression residuals divided by residual volatility over six or twelve months, skipping the latest month. Separately rank for low 63-day residual volatility, low 252-day market beta or small extreme gains. Buy leaders and subtract estimated basket beta times long notional from the existing index target.

## Comparison

Compare mixing ranks before selection with allocating 30% or 50% to a separate basket. Reverse the ranks and check early years, realized market sensitivity, and actual financing after combining index targets.

## Recorded result

From mid-2018 through 2024, the twelve- and six-month residual momentum rankings scored −0.361 and −0.272 Sharpe with a shared index hedge. A defensive composite fell from 1.660 in 2012–2016 to −0.039 in the later sample. Every tested defensive blend reduced the existing ranking’s 0.974 Sharpe, with the best blend at 0.725. The two arms were evaluated separately.

## Research value

2 + 2 + 1 + 1 — Testing the two components separately showed how the earlier advantage of the defensive ranking faded in a later period.

## Related techniques

- [Combining opposite index targets before routing the hedge](../techniques/portfolio/opposite-proxy-netting.md)

## Related leads

- [Combining stock ranks before or after selection](combining-stock-ranks-before-or-after-selection.md)
- [Stock momentum ranked by residual information ratio](stock-momentum-ranked-by-residual-information-ratio.md)
- [Sector-relative low beta with explicit hedging](sector-relative-low-beta-with-explicit-hedging.md)

## Sources

- [Separate value and momentum portfolios versus composite ranking](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6255159)
- [Residual Momentum](https://pure.eur.nl/en/publications/residual-momentum/)
- [Betting against beta](https://ideas.repec.org/a/eee/jfinec/v111y2014i1p1-25.html)
- Idiosyncratic volatility and equity returns in the 2006 Ang, Hodrick, Xing and Zhang study · `src-c6bc3870dec7`
