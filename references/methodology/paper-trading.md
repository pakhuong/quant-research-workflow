# Paper trading and operational readiness

Use sanitized observations from simulation or paper trading. Verify the mode before running a simulator. Only start, pause or change a paper process at the user's request. Keep live systems outside this workflow.

## Reconcile a paper run

Identify the strategy snapshot, configuration, input versions, clock and observation interval. Replay the same interval with the same capital, warm-up and position state. Exclude the reconciliation interval from candidate ranking and independent evaluation.

Match decisions by instrument, event time, side and strategy version. Count both unmatched and matched events. Trace each material difference through data arrival, signal, order intent, available capital, rejection, simulated fill and recorded balance. Quantify its effect on return and risk. Preserve discrepancies when evidence is missing. Resolve material differences before claiming readiness. If a fix changes the candidate, version it and return to development.

## Monitor

Define expected ranges, minimum observations, cadence and alert thresholds before judging the run. Compare signal frequency, missing or stale inputs, order rejection and fill rates, latency, costs, exposure, net performance and drawdown to the study's expectations. Report the observation window and sample for each metric.

For a breach, specify what should pause new simulated entries, who checks pending orders and positions, and what evidence permits resumption. Separate an observed breach from a proposed response. Without paper data, deliver the monitoring plan and mark readiness unverified. Simulated fills cannot establish live execution quality.
