# Crypto spot and derivatives

## Session and data

Identify the venue, historical listing interval, quote asset, settlement asset and product. Choose an explicit daily boundary for continuous trading. Check maintenance periods, symbol migrations, delistings and feed outages. Reconcile missing bars with trades or venue status. Coinbase Exchange omits intervals without ticks in its candle response. [Coinbase candle definitions](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles)

## Execution and costs

- Verify historical tick size, quantity increments, minimum notional, fee tier, liquidity, price bands and order rules. Distinguish passive fills from crossing the spread. Test partial fills and unavailable liquidity.
- For spot, verify inventory and borrowing before simulating shorts. Value collateral and quote currencies in the reporting currency. Stress conversion rates where material.
- For perpetuals, identify linear or inverse payoff, margin mode, maintenance tiers and the price series used for signals, triggers and liquidation. Reconstruct exposure at each funding event using historical rates, timestamp, direction and applicable notional. Use the venue's actual schedule. [Bybit funding calculations](https://www.bybit.com/en/help-center/article/Funding-fee-calculation)
- For an expiring product also use the [futures notes](futures.md). Verify contract specifications against the applicable venue and date.

Check an example fill near the quantity minimum. For perpetuals, reconcile a position held across a funding event with one closed just before it.
