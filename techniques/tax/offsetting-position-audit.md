# Checking offsetting positions on the filled trade tape

A target that nets opposite index exposures can still leave both instruments held while orders execute. Test the modeled restriction by reconstructing signed holdings from actual fills. Specify whether the policy concerns any simultaneous holding, a closing position or both.

## Establishing coverage

List the required portfolios, instruments, initial holdings and trading sessions. Fail the check as incomplete when an expected tape is absent, a symbol cannot be mapped, a quantity is missing or a starting balance is unknown. An account with verified zero activity is a separate outcome. Record the number of files, sessions and fills reconciled.

Within each portfolio, apply signed fills in execution order. Include corporate actions and contract expirations. After each event, flag a positive position in the index fund combined with either a short index contract or a positive inverse-fund holding. Save the opening and closing times of each overlap. At every session close, including quiet days, compare reconstructed holdings with an independent snapshot and separately count overnight overlaps.

## Positive and negative controls

Begin with ten index shares. Sell one index contract at 10:00 and liquidate the shares at 10:05. An event-level audit should detect five minutes of overlap while the closing check finds none. Move the sale of shares to the next morning and require one closing violation. Remove the entire tape and require an incomplete result.

If the data have only session dates, restrict the conclusion to closing holdings. This is a mechanical screen for a declared list of exposures. Tax treatment requires separate analysis.

## Research value

2 + 3 + 1 + 0 — A zero count can describe an empty input set or a closing snapshot that missed an intraday overlap.

## Project evidence

- [A closing-position check with no minimum tape count](../../cases/study-offsetting-position-audit.md)

## Related techniques

- [Combining opposite index targets before routing the hedge](../portfolio/opposite-proxy-netting.md)
- [Reconciling annual gains with instrument-level tax records](../tax/tax-ledger-reconciliation.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
