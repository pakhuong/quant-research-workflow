# Quantitative trading research

[`quant-research-workflow`](SKILL.md) helps an AI agent turn a trading idea into a testable hypothesis, compare strategies after costs, and record what the evidence supports. Use it for one research question or a full study. It covers historical simulation and paper trading. Live trading is outside its scope.

## Install

Run the [skills CLI](https://skills.sh/docs/cli) in the project where you plan to do the research.

```sh
npx skills add pakhuong/quant-research-workflow
```

Start a fresh agent session in that project. To try the skill without market data, ask your agent to define a hypothesis.

> Use $quant-research-workflow to turn my observation that stocks with large opening gaps reverse before the close into a testable hypothesis. Define the benchmark and a rejection rule. Stop before collecting data.

The skill includes [market notes](references/markets/), a [research record](assets/research-record.md) and a [version lock](assets/lock.md). Planning requires no Python environment or trading framework. The optional validation scripts use the Python standard library.

### Link a local checkout

If you edit the skill locally, you can link this checkout instead of installing it with the CLI. Run these commands from the repository root if the destination is free. Keep only one installation active.

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD" "$HOME/.agents/skills/quant-research-workflow"
```

## Example requests

- "Use $quant-research-workflow to check whether my backtest used data that arrived after each trade decision."
- "Use $quant-research-workflow to compare the two strategies in this project on development data. Include fees and slippage."
- "Use $quant-research-workflow to resume the study in research/carry/record.md and identify what still prevents confirmation."

Study files follow the host project's conventions or default to `research/<study-name>/` in that project. Keep the record, prior data use and version locks available across sessions. An independent evaluation requires explicit authorization and agreed criteria. See the [holdout protocol](references/methodology/holdout.md).

## Validate the checkout

Run the tests from the repository root. They use temporary directories and synthetic timestamps. They need no market data or network connection.

```sh
python3 -B -m unittest discover -s tests -v
```

The [data guide](references/methodology/data.md) shows how to check date windows and decision timelines. Neither script reads strategy code or determines whether a study is sound.
