# Abnormal off-exchange short-sale activity

**Lead L075**

Persistent changes in a stock’s short-sale share may contain information obscured by normal wholesale trading patterns.

## Proposed rule

After publication compute non-exempt short volume divided by positive total volume. Subtract the 252-day average from the 63-day average, requiring 200 valid observations in the longer window. On the tenth monthly session buy the lowest and short the highest sector quintiles, allocating 50% per side.

## Comparison

Compare raw short-volume ratios and exclude incomplete history. Separate daily activity from outstanding short interest.

## Recorded result

The available short-sale feed began in August 2018 and missed 2015–2017. Its documented end-of-day timing also changed across the sample. The study was deferred pending direct observation of delivery times and a solution for incomplete history.

## Research value

2 + 2 + 1 + 1 — A 2018 start date and changing publication schedule invalidate a uniform short-volume history extending back to 2015.

## Related leads

- [Off-exchange short volume restricted to rising stock days](off-exchange-short-volume-restricted-to-rising-stock-days.md)
- [Short-exempt trading activity across reporting eras](short-exempt-trading-activity-across-reporting-eras.md)
- [Off-exchange volume share with split-consistent denominators](off-exchange-volume-share-with-split-consistent-denominators.md)

## Sources

- [QuantConnect FINRA Regulation SHO dataset](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/financial-industry-regulatory-authority/regulation-sho)
- [FINRA information notice on short sale volume data, May 10, 2019](https://www.finra.org/rules-guidance/notices/information-notice-051019)
- [Shorting Flows, Public Disclosure, and Market Efficiency](https://doi.org/10.1016/j.jfineco.2019.05.018)
- [FINRA short sale volume data catalog](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data)
