# Intraday bands and lagged volatility threshold

**retained**

L152. A proposal to skip low-volatility entries used a prior-day index threshold of 15. An audit identified sensitivity just above that threshold and the next version moved it to 13.5. The later implementation checks prior-session volatility, the direction of the opening gap, a checkpoint-specific band and volume-weighted average price. The threshold was selected through research. Its proximity to an observed performance change warrants fresh testing elsewhere.
