# Quantitative trading research

Use this [Agent Skill](SKILL.md) for a single research question, one stage of a study or a full evaluation. It can start with an observation, an existing strategy, or a research record. It supports historical simulation and paper trading. Live trading is outside its scope.

## Install

The repository root is the skill directory. Place it in your agent's skills directory as `quant-research-workflow` or link an existing checkout. For a user installation in `~/.agents/skills`, run these commands from the repository root when the destination is free.

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD" "$HOME/.agents/skills/quant-research-workflow"
```

Keep one active installation. Start a fresh agent session in the project where the study belongs. The skill includes its own references and templates. It needs no sibling skills, trading framework or Python environment for planning. Both optional validation scripts use the Python standard library. The tools and data for actual experiments depend on the study.

## Example requests

- "Use $quant-research-workflow to turn my observation about opening gaps into a falsifiable hypothesis. Stop after stage 1."
- "Use $quant-research-workflow to compare the two strategies in this project on development data. Include fees and slippage."
- "Use $quant-research-workflow to resume the study in research/carry/record.md and identify what still prevents confirmation."

Study files follow the host project's conventions or default to `research/<study-name>/` in that project. Keep the record, prior data use and version locks available across sessions. An independent evaluation requires explicit authorization and agreed criteria. See the [holdout protocol](references/methodology/holdout.md).

## Validate the checkout

Run the tests from the repository root. They use temporary directories and synthetic timestamps. They need no market data or network connection.

```sh
python3 -B -m unittest discover -s tests -v
```

The [data guide](references/methodology/data.md) shows how to check date windows and decision timelines. Neither script reads strategy code or determines whether a study is sound.
