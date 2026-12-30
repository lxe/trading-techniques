# Separating industry leadership from follower reversal

An industry diffusion test asks whether price changes among heavily traded firms predict later moves among less traded firms in the same group. At each weekly cutoff, rank industry members by trailing median dollar volume. Define the top 30% as leaders and reserve the rest as followers. Compute a dollar-volume-weighted five-session leader return for each industry. Score followers by that return minus half their own five-session return. Rank followers across the eligible universe and form opposing portfolios from the upper and lower tails.

## One weekly construction

Freeze membership as known at the final session close of each week. For example, require ten names per industry and twenty valid daily observations per name. Estimate each stock’s liquidity as the median of closing price times shares traded over those twenty sessions. Select the top 30% by count, rounding down. Use those same median dollar volumes to weight leaders’ five-session total returns. Exclude leaders from the subsequent portfolio. Use security ID to break liquidity ties.

At the next open, buy followers in the highest fifth of scores and sell short those in the lowest fifth, with equal weights within each side and a 50% gross budget per side. Round group sizes down, split ties by stable ID and skip if either side is empty. Retain until the next weekly rebalance.

## Where the follower score comes from

Two leaders have dollar volume weights of 75% and 25% and returns of +4% and −2%. Their weighted return is +2.5%. A follower up 1% scores +2%, while one down 3% scores +4%. The second score can look strong because the follower fell, even though both followers received exactly the same leadership information. A score using only the leaders would leave them tied.

The construction embeds a short-term reversal bet. Sorting within each industry would cancel the common leader contribution entirely and rank only on the follower’s own return. Sorting across groups preserves leadership variation but can create large unintended industry positions. Changes in sector membership and leader status also generate turnover before the forecast has changed.

Compute leader-only, follower-only and combined variants. Repeat with leader returns reassigned to a different industry while retaining every follower’s own history. Report active industry weights and trading costs. For a clean causality test, hold the eligible universe fixed and alter tomorrow’s volume to ensure today’s leader assignments remain unchanged.

## Research value

1 + 1 + 1 + 1 — The result depends on point-in-time industry membership and the definition of a leader.

## Method reference

- [Industry Information Diffusion and the Lead-Lag Effect in Stock Returns](https://ideas.repec.org/a/oup/rfinst/v20y2007i4p1113-1138.html)

## Project evidence

- [Separating industry leadership from follower reversal](../../cases/study-industry-leader-diffusion.md)

## Related techniques

- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Testing direction with inverted and delayed signals](../design/inverted-controls.md)
