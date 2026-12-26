# Dated futures and commodities

## Session and data

Identify the exchange, contract month, quote unit, tick value, multiplier, currency, trading session and settlement window. Map overnight trades to the correct exchange business date. Obtain historical rules for price limits, first notice, last trade and cash or physical settlement. For commodities record grade, delivery location and seasonality where relevant.

Store contract-level data alongside any continuous series. Specify how and when the active contract changes. A volume-based roll can use only volume available at the decision. Use the tradable contracts for fills and profit or loss. A splice in a continuous series is not a trade. [CME contract expiration and rolls](https://www.cmegroup.com/education/courses/introduction-to-futures/understanding-futures-expiration-contract-roll)

## Execution and costs

- Model both roll legs, spread execution, exchange and clearing fees, commission, liquidity and slippage. Include delivery exposure only if the study models it. Otherwise specify an exit before applicable notice and delivery constraints.
- Reconcile settlement cash flows and open position value against the contract's settlement method. Track initial and maintenance requirements, available collateral and forced reductions. Keep settlement cash flows out of any duplicate price profit calculation. [CME daily settlement](https://www.cmegroup.com/education/courses/introduction-to-futures/mark-to-market)
- Stress limit moves, trading breaks and shifts in liquidity. Check whether the pricing model permits zero or negative prices before using log returns.

Hand-check a one-tick move in account currency. Replay a roll with unchanged contract prices and verify that the price gap between contracts creates no artificial trading gain.
