# Statistical design and selection

## Before comparing results

Write the estimand, sampling unit, horizon, eligible observations, benchmark, minimum relevant effect and uncertainty method. Choose the confidence level, one-sided or two-sided alternative, minimum evidence, trial budget and stopping rule in advance. Explain how sample requirements reflect variability and dependence. Label choices made after inspection as exploratory.

Use expanding or rolling training windows within development. Fit features, transformations, models and parameters on earlier observations only. Score the next unseen interval, then advance. Decide how to combine folds without counting any outcome twice. Match each fold to the intended forecast horizon. [Hyndman and Athanasopoulos describe rolling forecast origins](https://otexts.com/fpp3/tscv.html).

## Estimate uncertainty

- Pair portfolio returns over the same investable intervals, including idle periods. Use a common calendar and currency. Distinguish a true idle period from missing data. For signal tests use the original prediction unit.
- Inspect serial dependence, overlapping horizons, common market shocks and unequal exposure. Report dates, instruments, observations, trades and independent groups where estimable. A thousand positions on one market event do not establish a thousand independent observations.
- Use a method appropriate to the dependence structure. For a roughly stationary, weakly dependent return difference series, consider resampling contiguous blocks. Explain the block length, preserve pairing and check sensitivity. Address cross-sectional dependence when pooling instruments. Report when the data cannot support a reliable interval.
- Count variants, abandoned trials, alternative outcomes and repeated inspections within the family of claims. Specify how the analysis accounts for selection and multiple testing. Archive the search history. Explain the limits of inference if the search history is incomplete. [Harvey, Liu and Zhu study multiple testing in return predictors](https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF).

## Decide

Show effect sizes and uncertainty alongside net performance and risk. Check stability across time, assets, directions and modest parameter perturbations where the sample allows. Keep diagnostic variants out of selection. Record whether the apparent benefit came from forecasts, exposure changes or lower costs.

Rank eligible candidates with the predeclared selection rule. Preserve losses and negative findings. Stop on a rejection criterion. An imprecise estimate alone does not establish rejection. When evidence cannot resolve the predeclared question, report insufficient evidence. Outperforming a losing benchmark alone cannot establish that an absolute return or risk target was met.
