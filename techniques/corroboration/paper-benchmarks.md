# Selecting published benchmarks that challenge a model’s actual claim

A published model can improve on a weak baseline while losing to standard methods for the same prediction task. Search the literature for competing explanations and implementations before selecting a benchmark. Separate accuracy on an observed market surface from forecasting and trading performance.

## Build the comparison set

Start with the exact quantity claimed, such as an option premium at an unseen strike for a fixed expiry. Search for established interpolation methods, simple empirical fits and known limitations of the proposed model. For each source record the version, material actually inspected, equation or benchmark it supports and assumptions left open. A bibliographic record or abstract can identify a competing method. It rarely specifies enough to claim a faithful reproduction.

For a pricing study, include a constant-volatility reference, a quadratic fit to the implied-volatility smile and a flexible parameterization such as SVI. Declare the fitting variable, objective, parameter constraints and treatment of failed fits. Use identical training observations, forward price, expiry, interest-rate assumptions and evaluation strikes. Any quote used to derive a common forward must be excluded from the held-out set.

## Compare predictions in the claimed units

For an illustrative interpolation test, sort distinct strikes within one expiry and assign alternating strikes to training and evaluation. Group calls and puts at the same strike to avoid revealing the held-out price through put–call parity. Freeze the split before fitting. Convert each model's predictions to premium points before taking the square root of the mean squared pricing error.

In one 76-strike evaluation, a constrained expansion reduced error from 7.0360 premium points for the constant model to 2.9795. The quadratic and SVI alternatives reached 0.3271 and 0.2251. The conclusion depends on which alternatives were allowed to compete.

Alternating strikes test interpolation within one chain. For a forecasting claim, hold out later dates and restrict fitting to labels completed before each forecast. For a trading claim, check executable bid and ask prices, sizing and costs separately.

## Research value

1 + 2 + 0 + 1 — A plausible model improvement can disappear when the comparison set includes established methods for the same task.

## Method reference

- [Option pricing expansion paper](https://arxiv.org/abs/cond-mat/0401192)
- [New York Fed report on density extraction](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr677.pdf)
- [Gatheral and Jacquier on volatility surfaces](https://arxiv.org/abs/1204.0646)

## Project evidence

- [Competing option pricing models on held-out strikes](../../cases/corroboration-paper-benchmarks.md)

## Related techniques

- [Measuring how a published effect changes before the first possible fill](../corroboration/paper-trade-gaps.md)
- [Separating a signal from passive exposure](../design/matched-controls.md)
- [Reporting data integrity and portfolio feasibility separately](../design/separate-verdicts.md)
