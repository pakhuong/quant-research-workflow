# Quantitative trading research

[`quant-research-workflow`](SKILL.md) helps an AI agent turn a trading idea into a testable hypothesis, compare strategies after costs, and record what the evidence supports. Use it for one research question or a full study. It covers historical simulation and paper trading. Live trading is outside its scope.

## Install

Run the [skills CLI](https://skills.sh/docs/cli) in the project where you plan to do the research.

```sh
npx skills add pakhuong/quant-research-workflow
```

The skill includes [market notes](references/markets/), a [research record](assets/research-record.md) and a [version lock](assets/lock.md). Planning requires no Python environment or trading framework. The optional validation scripts use the Python standard library.

## Example requests

Start a fresh chat in your project. Try this prompt without market data.

> I suspect that stocks with large opening gaps tend to reverse before the close. Use the quant-research-workflow skill to turn that idea into a testable hypothesis. Define a benchmark and a rejection rule. Stop before collecting data.

For an existing study, copy the prompt for your agent and adapt the task to your project.

| Agent | Example chat prompt |
| --- | --- |
| [Codex CLI and IDE extension](https://developers.openai.com/codex/skills/) | `Use $quant-research-workflow to check whether my backtest used data that arrived after each trade decision.` |
| [Claude Code](https://code.claude.com/docs/en/skills#pass-arguments-to-skills) | `/quant-research-workflow Compare the two strategies in this project on development data only. Include fees and slippage.` |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills#_use-skills-as-slash-commands) | `/quant-research-workflow Resume the study in research/carry/record.md and identify what still prevents confirmation.` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/#how-it-works) | `Use the quant-research-workflow skill to compare the fills in my paper trading log with the simulated fills. Flag any unexplained differences.` |

Gemini CLI uses the task description to select a skill. If it asks for approval, check that it selected `quant-research-workflow`.

Study files follow the host project's conventions or default to `research/<study-name>/` in that project. Keep the record, prior data use and version locks available across sessions. An independent evaluation requires explicit authorization and agreed criteria. See the [holdout protocol](references/methodology/holdout.md).

## Link a local checkout

If you edit the skill locally, you can link this checkout instead of installing it with the CLI. Run these commands from the repository root if the destination is free. For [Claude Code](https://code.claude.com/docs/en/skills), replace `.agents` with `.claude`. Keep only one installation active per agent.

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD" "$HOME/.agents/skills/quant-research-workflow"
```

## Validate the checkout

Run the tests from the repository root. They use temporary directories and synthetic timestamps. They need no market data or network connection.

```sh
python3 -B -m unittest discover -s tests -v
```

The [data guide](references/methodology/data.md) shows how to check date windows and decision timelines. Neither script reads strategy code or determines whether a study is sound.
