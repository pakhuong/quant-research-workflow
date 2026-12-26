# Equities and exchange-traded funds

## Session and data

Use the listing and execution venues' timezone, actual holidays, early closes, auction rules and session boundaries. Check whether data include extended hours. The NYSE publishes different session times by market. [NYSE hours and calendars](https://www.nyse.com/trade/hours-calendars)

Build the eligible universe by date with stable security identifiers. Include delistings, ticker changes, mergers and historical index membership. Distinguish raw tradable quotes, split adjustments, cash distributions and total returns. Verify how the provider records dividend and delisting returns. [CRSP data definitions](https://wrds-www.wharton.upenn.edu/documents/396/CRSP_US_Stock_Indices_Data_Descriptions.pdf#page=32)

## Execution and costs

- Use the filing's publication time for fundamental inputs. For revised series, recover the vintage known then. Check the timestamp for index additions and deletions before modeling a rebalance.
- Reconcile split-adjusted signals with contemporary share quantities, tradable prices and outstanding orders. Count each distribution once. Keep an explicit cash and entitlement ledger when settlement timing matters.
- Model auction cutoffs, trading halts, spreads, commission, market impact and applicable taxes. Check locate availability, borrow fees, recalls and distributions owed on shorts. For funds, distinguish traded prices from published asset values.

Replay a split or distribution and verify holdings and equity across the event. Test removal of a held security without assuming a fill at its last quoted price.
