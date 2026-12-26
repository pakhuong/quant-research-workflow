# Data and timing

## Acquire and document inputs

Inspect local inventories and schemas first. If coverage is insufficient, find an appropriate public source and download the required subset when the source permits it. Respect access terms and rate limits. Get authorization before using paid or authenticated access. Use configured access without exposing credentials. When blocked, document the exact gap and continue with design or synthetic correctness tests.

Record source links, retrieval time, snapshot or checksum, symbol mapping, coverage, timezone, session calendar, units and transformations. Keep raw inputs reproducible. Distinguish a market closure, a missing observation, an actual zero and a stale quote. Check duplicates, order, revisions, gaps and extreme values. Document exclusions and the effect of missing coverage.

Reconstruct membership and tradability at each decision, including delistings and inactive instruments. Test for survivorship bias in today's symbols and provider history. Preserve publication and revision times for fundamentals and economic releases. If only revised history exists, bound the effect or qualify the claim.

## Reserve the evaluation windows

Use inclusive starts and exclusive ends. Translate the venue's sessions into instants with explicit offsets. Account for clock changes and overnight sessions. Record the warm-up interval separately. Fit transformations only on past training observations.

- Use development for exploration, fitting and chronological validation.
- Reserve a disjoint reconciliation interval when comparing paper observations to a historical replay. Exclude it from ranking and holdout scoring.
- Reserve an independent holdout after development for confirmation. Until authorized and locked, check coverage and integrity through metadata only. Keep holdout values, charts, rankings and outcomes out of exploratory runs. Limit data requests and loaders to the authorized slice.

When a holdout is proposed, check the windows now and again before opening it. Locate [check_windows.py](../../scripts/check_windows.py) from the installed skill. In these commands set `SKILL_DIR` to the directory containing `SKILL.md`. The dates are examples.

```sh
python3 "$SKILL_DIR/scripts/check_windows.py" \
  --development 20220101-20240101 --holdout 20240401-20250101 \
  --reconciliation 20240101-20240401 --used 20210101-20220101
```

For historical-only work omit `--reconciliation` unless required locally. Use `YYYYMMDD-YYYYMMDD` for UTC midnights or a pair such as `2025-03-07T09:30-05:00/2025-03-10T16:00-04:00` for exact instants. Repeat `--used` for every relevant previously exposed interval across studies. The checker compares supplied dates only. Investigate gaps in the history before drawing a conclusion about independence.

## Test information timing

Trace a sample of raw events through publication, ingestion, feature construction, decision and first possible execution. Use completed bars for close-based decisions. For event-driven strategies, order events by when the strategy could observe them. If timestamps tie, establish event order or delay the decision. Purge training examples whose outcomes reach the evaluation window. Include publication delays and any overlap from the forecast horizon.

For a row-level audit, export a development CSV with the latest input availability and decision instant for each decision. For training rows add both label availability and the first instant of the corresponding evaluation fold.

```csv
available_at,decision_at,outcome_at,evaluation_start
2025-01-02T14:30:00Z,2025-01-02T14:30:01Z,2025-01-02T15:30:01Z,2025-01-03T14:30:00Z
```

Run `python3 "$SKILL_DIR/scripts/check_timing.py" timeline.csv` using the [timeline checker](../../scripts/check_timing.py). Use explicit offsets or `Z` for each timestamp. A pass verifies the supplied inequalities only. Establish that the export includes every relevant input and that the logged times match the source.

Both checks have manual equivalents. Without Python, compare interval endpoints and row times using available tools, record coverage and state what remains unchecked.
