---
name: quant-research-workflow
description: Research quantitative trading strategies across markets. Use to turn observations into testable hypotheses, design or run backtests, compare candidates, resume a study, evaluate a locked strategy on a holdout, or monitor paper trading.
---

# Quantitative trading research

Separate what the signal predicts from what a portfolio earns after costs. Report the evidence for each claim. Work with historical data, simulations and sanitized paper records only. Never place live orders, change a live system or read secrets.

## Start or resume

1. Identify the question and the requested scope. Answer method questions in chat. For a plan, propose the design and stop. For a single stage, check its prerequisites, perform that stage and stop. For a full study, continue while the evidence and permissions allow it.
2. Inspect the host project's instructions, research guide, glossary, relevant code, tests and data inventory. Honor stricter local rules, including required reconciliation or independent review. Use the project's tools and conventions when present. Specialist skills are optional. Resolve links and scripts relative to this `SKILL.md`. Run experiments and write results in the host project.
3. Find previous work by strategy, hypothesis and data history. Follow the user's path, then project convention. Otherwise create `research/<study-name>/record.md` from the [research record](assets/research-record.md) for work that produces a study. Keep earlier trials. Record a new version for changes to the hypothesis, decision rules or acceptance criteria.
4. For an observation, start at stage 1. For code or a prior record, verify the inputs, results and versions first. Resume at the earliest missing or invalidated step in scope. For a narrower request, explain any missing prerequisites that limit the result. Ask for a missing decision only if it changes what can safely proceed.
5. Read the relevant market notes before choosing data or modeling execution. Use [crypto](references/markets/crypto.md) for spot and perpetuals, [equities](references/markets/equities.md) for shares and funds, [futures](references/markets/futures.md) for dated contracts and rolls, and [forex](references/markets/forex.md) for currency pairs. Combine notes for mixed exposures. For other instruments, derive the same conventions from primary specifications.

## 1. Define the hypothesis

Use [hypothesis design](references/methodology/hypothesis.md) to check sources and competing explanations. Record a falsifiable forecast, a benchmark, a rejection rule and separate portfolio criteria. Propose missing criteria and label exploratory work. Establish which data informed the idea before reserving any holdout.

## 2. Prepare the data

Use [data and timing](references/methodology/data.md) to obtain permitted data, reconstruct the historical universe and check availability at each decision. Separate development, optional reconciliation and untouched holdout windows. Choose the [statistical design](references/methodology/inference.md) before comparing results. Test the prediction on development data. Stop evaluating a candidate when it meets an agreed rejection rule.

## 3. Implement the comparison

Use [strategy and simulation](references/methodology/simulation.md) to specify the candidates and benchmark. Implement and test the comparison in the host project, including when it starts empty. Verify that future observations cannot alter earlier decisions. Resolve material bias before interpreting a result.

## 4. Measure performance and risk

Run the development simulations with explicit data versions and dates. Follow the accounting and stress checks in [strategy and simulation](references/methodology/simulation.md). Reconcile the portfolio to cash flows and positions. Report net results, risk, costs and execution assumptions that could change the conclusion.

## 5. Assess uncertainty and select a candidate

Apply the [statistical design](references/methodology/inference.md) to chronological development results. Account for prior trials and selection. Select only an eligible candidate, reject it or report insufficient evidence. Keep a development finding exploratory even if it meets every proposed threshold.

## 6. Lock and evaluate once

Follow the [holdout protocol](references/methodology/holdout.md) before accessing independent results. Verify reproducibility, prior use, agreed criteria, the version lock and explicit authorization for this evaluation. An original request that explicitly includes the holdout suffices. A request to evaluate a strategy alone does not. Without these conditions, keep the holdout closed and report what is missing.

## 7. Monitor paper trading

Use [paper trading](references/methodology/paper-trading.md) to reconcile decisions and fills, evaluate monitoring thresholds and report operational readiness separately. If observations are missing, provide the monitoring plan and identify what remains unverified.

## Record the outcome

After each stage, append inputs, commands, findings, limitations and the next decision to the record. Explain why any skipped check does not apply. Distinguish an unavailable check from an inapplicable one. Preserve failed attempts and partial results. Continue independent work when a missing input blocks one branch.

For each tested claim, report **supported**, **rejected** or **insufficient evidence** under the applicable criteria. State the stage and whether the evidence is exploratory or confirmatory. Report the estimate and uncertainty, any unverified assumptions, and the paths to the record and reproducible artifacts. A plan has no measured outcome.
