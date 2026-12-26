# Strategy and simulation

## Specify the comparison

Write executable entry and exit rules, signal timing, order types, expiry, sizing, capital allocation, pending orders, leverage and risk limits. State the starting portfolio and how to handle positions at each boundary. Decide whether to liquidate, carry or mark positions before looking at results.

Define a benchmark that answers the question. For an incremental change, hold the universe, eligible inputs, data checks, execution, capital and unrelated rules fixed. Distinguish selection candidates from the benchmark and diagnostic perturbations. For a portfolio comparison, align dates, currencies and cash-flow conventions.

## Implement and test

Find the project's actual test and backtest commands. Inspect their defaults for rolling dates, downloads, evaluation ranges and order routing. Use an isolated simulation configuration. Keep the data loader constrained to the intended period. Confirm the report's strategy, run mode, date range and data version.

In an empty project, build the smallest reproducible implementation the claim needs. Prefer existing libraries where appropriate. Keep the data reader, decision rule, simulated fills and accounting independently testable. Save the code, dependencies, configuration, seed if relevant and exact rerun command alongside the study. Include a small synthetic case with hand-computed expected trades and cash balances. Synthetic checks establish implementation behavior only.

- Truncate future inputs at several decision times and compare earlier features and actions to the full development run. Vary warm-up length. Investigate differences that change a decision.
- Test missing data, unfinished intervals, rejected signals and concurrent orders. Cover both sides where applicable. Report which paths ran.
- Verify that a closing signal trades only at a feasible price after observation. If a bar touches multiple triggers and event order is unknown, bound the plausible outcomes or use finer data.
- Reproduce at least one full position lifecycle against an independent calculation. Check a losing trade and a no-trade period when available.

## Account for costs and risk

Reconcile ending equity to starting equity, external flows, realized and unrealized profit or loss, income and expenses in a common currency. Trace the gross-to-net difference. Count spread, slippage, impact, fees, borrow, financing, funding, taxes and roll costs where applicable. Identify costs already in fill prices. Keep cash transfers separate from trading returns.

Report cumulative net return, trade count, turnover, exposure, peak simultaneous risk including pending orders, and drawdown on marked equity. For positive running peaks, drawdown magnitude is `1 - equity / running_peak`. Show peak, trough and recovery dates when available. Flag insolvency and undefined ratios. Explain annualization, sampling and risk-free assumptions for any risk-adjusted metric.

Stress wider spreads, higher costs, latency, partial fills, gaps, liquidity limits and correlated losses where material. Estimate how much additional cost would erase the observed gain. State the unit, such as cost per unit of turnover, and rerun if behavior depends on costs. Report sensitivity to assumptions the simulator cannot verify.
