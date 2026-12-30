# Using morning credit and rate moves to test afternoon equity direction

A morning cross-asset test asks whether bond and credit moves predict the direction of equities later that day. Use two components. The long Treasury return is oriented by the sign of its prior correlation with equities. The credit return is adjusted for its usual response to intermediate Treasuries.

## Example using a shared 11:30 cutoff

Use simple returns from each fund’s regular-session open to its last completed observation by 11:30 New York time. Require all four instruments to have current observations. On the preceding sixty comparable mornings estimate the long Treasury–equity correlation and the ratio of high-yield credit covariance with intermediate Treasuries to intermediate Treasury variance. Call the latter ratio b.

    rates score = sign(correlation) × long Treasury return / rates deviation
    credit residual = high-yield return − b × intermediate Treasury return
    credit score = credit residual / residual deviation
    signal = (rates score + credit score) / 2

The deviations are sample standard deviations of the previous sixty long Treasury morning returns and sixty credit residuals, respectively. Save each historical residual with its then-known b. Require full windows and nonzero denominators. A zero correlation gives the rates score zero.

## A qualifying signal

Suppose the prior stock-bond correlation was −0.3, so the sign applied to rates is negative. A long Treasury loss of 0.6% against a usual morning deviation of 0.4% scores +1.5. Credit gains 0.1% as intermediate bonds lose 0.2%. With a duration beta of 0.5 the credit residual is +0.2%. A morning residual deviation of 0.25% gives +0.8. The combined score of +1.15 clears a one-unit trigger.

For example, trade one unit of the equity fund in the signal direction if its absolute value reaches one. Size using the last known equity price. Enter on the first quote at or after 11:31 and exit five minutes before the scheduled close. Skip shortened sessions lacking this interval.

Asynchronous ETF quotes can create an apparent lead if one leg still reflects an earlier market. A fixed equity response can also fail when the correlation sign changes. When the sign is zero, retaining the original averaging divisor cuts the credit component in half. Renormalizing then changes the trading rule.

Test the rates and credit components separately. Compare with equities’ own morning momentum using identical entry and exit times. Delay the entire trade by one minute and stress the spread. Verify that changing the fill quote cannot affect submitted quantity.

## Research value

2 + 2 + 1 + 1 — Stale credit observations can masquerade as a lead over afternoon equity returns.

## Method reference

- [Common shocks in stocks and bonds](https://ideas.repec.org/a/eee/jfinec/v142y2021i2p880-904.html)
- [Common shocks in stocks and bonds](https://ideas.repec.org/p/nbr/nberwo/28184.html)

## Project evidence

- [Using morning credit and rate moves to test afternoon equity direction](../../cases/study-morning-credit-lead.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
