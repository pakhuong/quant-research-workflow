# Foreign exchange

## Session and data

Identify the product, base and quote currency, account currency, dealer or venue and historical trading calendar. Map the provider's daily cutoff, weekend gaps, daylight saving changes and holidays for both currencies. Spot foreign exchange trades across multiple venues. Keep quote provenance with each series. [BIS survey of foreign exchange execution](https://www.bis.org/publications/qr-202512/fx-trade-execution-landscape-through-prism-2025-bis-triennial-survey)

## Execution and costs

- Verify quote direction, pip size, lot increments and whether bars contain bid, ask or midpoint prices. For marketable orders model buys at the ask and sells at the bid, plus any additional slippage. Use the applicable trigger side for stops. Stress spread widening around the daily cutoff and major releases.
- Convert profit, loss, margin and financing to the account currency at observable rates. Align cross rates by availability. For a portfolio aggregate exposure by currency as well as by pair.
- Reconstruct rollover debits and credits for each side using the provider's cutoff, value dates, holiday adjustments and fees. Verify how many days each event covers. [OANDA financing example](https://www.oanda.com/us-en/trading/financing-fees/)
- For forwards check tenor and forward points. For listed currency futures follow the [futures notes](futures.md) and the contract's own settlement terms.

Check a round trip at unchanged bid and ask. Reconcile the spread cost, financing events and currency conversion separately.
