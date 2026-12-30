# Choosing and auditing trading research datasets

Choose a dataset by the decision it must support. A minute bar can show that a price threshold was crossed during an interval. It cannot establish whether a limit order joined the queue before that trade. A revised earnings history can describe a company’s past while giving the wrong answer to a historical ranking query.

For each input record the instrument, observation interval, source version, release time, receipt time, processing completion and earliest permitted decision. Save currency, units, adjustment basis and expected session calendar. If delivery time is unknown, label any assumed delay and test a longer delay. The links below identify sources used or considered in research. Access, fees, licenses and current coverage need separate checks.

## Equity minute bars

| Source | Suitable question | Check before combining feeds |
|---|---|---|
| [DissidentAI minute archive](https://huggingface.co/datasets/DissidentAI/OHLCV-1m-PARQUET_1992_2026_MARKET_DATA) | Can an intraday rule be screened over an earlier period? | Inspect the specific instrument’s first date and ticker changes, including QQQQ to QQQ. Confirm the underlying source and adjustment convention. |
| [Alpaca market data](https://docs.alpaca.markets/us/docs/about-market-data-api) | How does the result change on a consolidated US trade feed? | Preserve feed selection and adjustment settings. Record entitlement and delay assumptions separately from trade timestamps. |
| [Databento OHLCV](https://databento.com/docs/schemas/ohlcv) | What traded on the selected venue or dataset? | Record venue and schema. A venue-specific XNAS.ITCH bar and a consolidated bar can have different prices and volume at the same instant. |

A historical comparison of 12,558 QQQ bars in January 2016 recorded a median price discrepancy of 0.00 basis points and a 95th percentile of 0.94. These figures describe matched observations for one instrument and month. They leave missing checkpoints, volume differences and corporate actions unresolved.

### Check a feed handoff

Normalize [bar timestamps](../techniques/data/bar-label-normalization.md) before joining. For example, a UTC timestamp that corresponds to 09:30 Eastern on a start-labeled one-minute bar identifies an interval ending at 09:31. If the vendor delivers it three seconds later, a 09:31:02 decision still cannot see it. An end-labeled feed requires no additional minute. Resolve daylight saving and early closes from the exchange calendar.

Join both feeds to the expected session schedule by instrument and completed interval. Count observations unique to either feed and checkpoints missing from both. For matched positive prices calculate `10,000 × (candidate / reference − 1)` in basis points. Compare open, high, low, close and volume independently. Recompute the feature and count altered decisions. Missing the first minute on twenty different days can invalidate twenty opening ranges even when nearly all prices match.

Use an explicit [feed priority and revision rule](../techniques/data/feed-precedence.md). If one provider lacks 09:32, a price feature might allow a substitute. A consolidated-volume indicator may need to mark the whole interval unavailable. File order is a poor way to make that decision. The [overlap audit](../techniques/data/overlap-feed-audit.md) gives concrete acceptance tests.

### Preserve the acquisition record

Before requesting metered data, inventory existing partitions by dataset, schema, instrument, requested period and revision. Estimate cost only for uncovered intervals. Verify the delivery status of interrupted requests before retrying. Keep raw objects separate from derived columns so a new timezone or split rule does not require a second purchase.

For large archives, benchmark whole monthly downloads against range reads. Compare request counts, bytes, elapsed time and output keys. Store source digests and transformation versions with each filtered month. A restored old partition can preserve its original timestamp and silently evade a newest-file check. See [metered acquisition](../techniques/data/vendor-download-manifest.md), [monthly staging](../techniques/data/monthly-parquet-staging.md) and [cache invalidation](../techniques/data/market-cache-freshness.md).

## Daily prices, volatility and cash

**Prices and distributions.** For an exploratory daily screen, [yfinance](https://github.com/ranaroussi/yfinance) is one way to retrieve price history. Record the actual adjustment setting. An adjusted return series can already include distributions. If the simulation credits dividends separately, use raw prices and [reconcile corporate actions](../techniques/data/raw-action-accounting.md). In a simple example, 240 eligible shares dropping from $100 to $99.50 on a $0.50 distribution lose $120 in market value and accrue a $120 receivable. That receivable may remain unavailable for purchases until settlement.

A long price history does not imply historical universe coverage. Check membership dates, delistings and changes in security identifiers before ranking. A complete response to a query for today’s constituents can still omit firms that disappeared. Establish [minimum coverage before screening](../techniques/data/universe-quorum.md).

**Implied volatility.** Cboe publishes separate series for [VIX9D](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX9D_History.csv), [VIX](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv), [VIX3M](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv), [VIX6M](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX6M_History.csv), [VVIX](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VVIX_History.csv) and [SKEW](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv). Calculate each ratio only on jointly available dates. Check whether the signal uses volatility or variance. For example, a VIX observation of 20 corresponds to decimal volatility of 0.20 and squared volatility of 0.04. A change in the index cannot stand in for the return on a tradable volatility future.

**Cash and yields.** [Three-month](https://fred.stlouisfed.org/series/DGS3MO), [two-year](https://fred.stlouisfed.org/series/DGS2) and [ten-year](https://fred.stlouisfed.org/series/DGS10) Treasury yields support different comparisons. A risk-free benchmark for a return interval should carry the rate available at its start. Under a simple convention of 252 equal sessions, 5.04% annual interest gives 2 basis points per session. An actual-days convention accrues three calendar days between ordinary Friday and Monday closes.

A fallback can change the economic definition of a column. For example, replacing an unavailable three-month constant-maturity yield with a bill quote while preserving the column label hides a source change. Retain the series ID for every observation and separate [benchmark accrual](../techniques/data/point-in-time-rate.md) from actual borrowing charges and cash interest.

## Futures, crypto and funding

**Contract identity.** A continuous futures symbol can switch from March to June between two marks. Suppose March stays at 100 and June stays at 102. A stitched price chart may imply a 2% gain across the switch, although neither contract moved. Preserve the contract identifier, expiry and multiplier with every bar. At a roll, account for exiting and entering separately, including costs. See [contract identity](../techniques/data/contract-identity.md).

For curve research, verify that the front and second prices are simultaneous and represent distinct maturities. Use unadjusted prices for the cross-contract spread and a roll-aware return history for trends. A daily root symbol alone cannot establish the shape of the curve.

**Spot and perpetuals.** The [Binance monthly futures archive](https://data.binance.vision/data/futures/um/monthly/) is a starting point for historical perpetual prices and funding observations. Match the exact venue, contract, currency and timestamp units. Store funding instants in UTC even if daily market data use date labels. Check missing or duplicated events and infer no universal payment interval from one instrument.

Apply each payment to the position in force at the funding instant under the venue’s sign convention. An entry after the first payment of the day should not inherit it. Compare spot and perpetual calendars before calculating basis and keep funding, price movement and fees in separate ledger columns.

## Releases, positioning and disclosures

| Source | Signal input | Critical timing distinction |
|---|---|---|
| [Treasury auctions](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query) | Security type, maturity and event date | Separate announcement, auction, result and settlement. A trade based on the schedule can precede the result. A surprise trade must wait. |
| [CFTC positioning archives](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm) | Market code, trader group, long and short contracts, open interest | The observation date precedes disclosure. Join the [release schedule](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm) and inspect holiday exceptions. |
| [New York Fed primary dealers](https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics) | Maturity-specific inventories and settlement failures | Reconcile units, reporting populations, revisions and actual publication lags before combining exposures. |
| [Federal Reserve calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) and [Philadelphia Fed employment vintages](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/employ) | Scheduled statements and first-published payroll estimates | A scheduled date defines an event window. A surprise needs the initial release and an expectation frozen beforehand. |
| [SEC insider transactions](https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets) | Transaction type, issuer and filing identity | A trade date can precede public disclosure by days. A quarterly archive may arrive later still. |

A comparison of two insider datasets examined 321,608 filing, issuer and direction combinations. The second source lacked 595 and disagreed on 3,483 dates. Resolve disagreements against the original filing’s acceptance time and log ambiguous matches. For financial statements, select the latest available version of each period before ranking periods. A later amendment must leave earlier rankings intact. See [filing-time reconstruction](../techniques/data/filing-time.md).

## News and forecasts

A news timestamp can mean publication, crawler discovery, archive creation or local receipt. The [GDELT batch listing](https://data.gdeltproject.org/gdeltv2/lastupdate.txt) and [knowledge graph schema](https://data.gdeltproject.org/documentation/GDELT-Global_Knowledge_Graph_Codebook-V2.1.pdf) help identify the underlying files. In a historical audit of 45 archive probes, 43 metadata requests succeeded and two files were missing. A simulation using a one-hour delivery cushion is a delay experiment. Only recorded receipt and processing times establish what a particular system knew.

When comparing historical news with a [streamed feed](https://www.quantconnect.com/data/tiingo-news-feed), record each story version and the ticker mapping available then. At each cutoff compare the full eligible sets, including stories seen on only one path. Repeating the comparison on their intersection hides missed polls and late arrivals.

Weather data pose a similar problem. Use original [archived bulletins](https://mesonet.agron.iastate.edu/nws/text.php) and compare them with [National Hurricane Center verification material](https://www.nhc.noaa.gov/verification/verify2.shtml). One archive of 4,293 Atlantic storm messages required screening retransmissions and corrections. A final storm track includes later observations. Keep it separate from the forecast available at entry.

## Historical options

| Candidate source | Example coverage in an earlier audit | Appropriate check |
|---|---|---|
| [SPY preservation mirror](https://github.com/anahatsingh-ui/options-dataset-hist) | Eighteen yearly partitions covering 2008–2025 | Check expiry, strike, quote time and duplicate contracts. Verify upstream lineage before treating another distribution as independent. |
| [HistoricalData.net samples](https://historicaldata.net/samples.html) | 127 sessions in July–December 2022 | Match contracts on common dates and timestamps. |
| [Cboe interval quotes](https://datashop.cboe.com/option-quote-intervals) | One official sample for September 21, 2023 | Inspect bid, ask, size and interval conventions. A single date cannot establish long-run liquidity. |
| [OptionsDX](https://www.optionsdx.com/product/spy-option-chains/) and [DoltHub](https://www.dolthub.com/repositories/post-no-preference/options) | Candidate sources with access or coverage still to confirm | Require usable observations and permission for the intended use before counting either as replication evidence. |

For a multi-leg position, match underlying, expiry, strike, right, multiplier and settlement convention. Require simultaneous executable quotes for every leg or record an explicit missed trade. A daily volatility surface can support a model comparison while leaving execution costs unresolved. Apply the [data eligibility checks](../techniques/data/data-eligibility-matrix.md) separately for research features and executable quotes.
