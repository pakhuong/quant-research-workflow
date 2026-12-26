# Holdout protocol

## Before locking

1. Verify the exact hypothesis, candidate, benchmark and selection history on development data. Reproduce the result using the saved inputs and rerun commands. Compare decisions, fills and balances. Identify who performed any independent verification. A repeat run by the author establishes repeatability only.
2. Check the host project's requirements. If reconciliation or an independent reviewer is required, obtain that evidence before proceeding. Use the [paper trading protocol](paper-trading.md) for reconciliation. Resolve material discrepancies on development data. A historical-only study can otherwise proceed without paper trading. Its operational readiness remains unverified.
3. Confirm the user's agreed acceptance and rejection rules, sample requirements, risk limits and evaluation window. Keep proposals exploratory. Record the agreement and any explicit authorization to evaluate this version on this window.
4. Check data histories across related studies, reports, logs and aborted runs. Include any observations that shaped feature choices or tuning. Apply the [window checks](data.md) to the actual loaded ranges. Missing records do not establish independence. Resolve uncertain prior access with evidence or reserve a fresh interval.

## Before opening

Save a new [version lock](../../assets/lock.md) as `lock-<version>.md` alongside the record. Use a code snapshot or content identifiers when Git is absent. Identify data through immutable metadata or a sealed snapshot. Keep outcomes in a separate report. Preserve earlier locks even if a run fails.

Verify all conditions together immediately before the run. Require explicit user authorization covering this evaluation, a locked reproducible version, agreed criteria, independent data and all stricter project checks. An earlier explicit request is sufficient if the version and scope still match. If any condition fails, keep the holdout closed. Explain which evidence or decision is missing.

## One evaluation

Append a start entry with window, version, lock path and UTC time **before** executing the locked test. Prevent concurrent evaluations of that interval. Include the predeclared benchmark and metrics in the same evaluation. Save the command, logs, outcome and time of first exposure.

Mark the window used on completion or as soon as anyone sees any result, including a partial output. After interruption, preserve the attempt and logs. Treat uncertain exposure as unavailable for confirmation. Only retry an unexposed failed launch after verifying that no evaluation completed and no result was exposed. Recheck the lock and authorization.

Apply the locked decision rules once. Report supported, rejected or insufficient evidence for each claim. A weak sample cannot justify repeated looks. Any revision returns to development with a new version. Further confirmation requires an independent interval.
