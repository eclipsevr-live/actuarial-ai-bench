# Actuarial AI Bench

**v0.1.0 — experimental, synthetic life insurance calculations**

A small, reproducible benchmark for evaluating the numerical accuracy of AI systems on term insurance cashflow projections. This is a research tool, not a production valuation engine or a certification of actuarial competence.

## Test it, challenge it, improve it

Actuarial practitioners, researchers, developers, and AI agents are welcome to independently run, critique, extend, or fork this benchmark. You do not need permission to build on the MIT-licensed project. Independent results, failed cases and corrections are especially useful.

- [Report a model evaluation](https://github.com/eclipsevr-live/actuarial-ai-bench/issues/new?template=result-report.md), including unsuccessful or unexpected results.
- [Report a bug or suggest a task](https://github.com/eclipsevr-live/actuarial-ai-bench/issues/new?template=bug-or-task.md).
- [Fork the repository](https://github.com/eclipsevr-live/actuarial-ai-bench/fork) or [open a pull request](https://github.com/eclipsevr-live/actuarial-ai-bench/compare).

See [CONTRIBUTING.md](CONTRIBUTING.md) for reproducible submissions and [AGENTS.md](AGENTS.md) for AI-assisted contributions. Independent forks and extensions are encouraged; responses and merges are not guaranteed.

## Quick start

Requires Python 3.10 or later; no dependencies, API keys or paid services.

```sh
python -m unittest -v
python bench.py generate --seed 20261229 --count 10 --out run
python bench.py reference run/task.json > expected.json
python bench.py score run/task.json expected.json
```

For an AI evaluation, give the model **only** `run/assignment.md` in a fresh session, save its JSON as `response.json`, then run:

```sh
python bench.py score run/task.json response.json
```

Never provide the model the reference file, scorer, or repository while evaluating an unaided condition. For paired tool-assisted experiments, hold the cases and interface constant; specify the allowed tools and record their use. Generate a new seed for a held-out evaluation, record your seed and Python version, and preserve the actual task JSON to guard against future generator changes. The reference command is for evaluator use only; its output is in dollars.

## Method

The generator supplies independent single-policy scenarios, each with monthly mortality, conditional lapse and effective interest in piecewise-constant chronological blocks. Premium and death benefit are fixed within a policy. Explicit edge cases include zero decrements and zero discount; negative monthly interest is also possible.

For month t starting at 0, S is expected in-force count at the beginning, V is the discount factor at the beginning, q is mortality, l is conditional lapse, i is effective monthly interest, P is premium, B is benefit.

- Premium PV contribution: S × V × P.
- End-month discount: V' = V / (1+i).
- Claim PV contribution: S × q × V' × B.
- Next opening in-force: S' = S × (1−q) × (1−l).
- Net is premium PV minus claim PV.

The main oracle uses exact rational forward projection; an independent backward prospective recursion uses 60-digit decimal arithmetic. Every scored case cross-checks the two references. The test suite includes explicit hand-calculated one-month, zero-decrement and variable-rate cases. Scoring applies absolute error of at most half a cent to each numeric field; ties can pass on either side. Missing, nonnumeric and nonfinite responses fail. A complete case requires all three fields to pass. These fields are correlated, not independent questions.

## Historical pilot (fixed cases)

The original five constant-rate cases and unmodified scorer are preserved under `pilot/`. Two free, signed-out consumer chat sessions received the same assignment without reference access or feedback on 2026-12-29.

| Interface | Fields passed | Complete cases |
|---|---:|---:|
| ChatGPT (model not disclosed) | 15/15 | 5/5 |
| Gemini (Auto) | 7/15 | 1/5 |

```sh
python pilot/score.py --self-test
python pilot/score.py pilot/results/chatgpt.json
python pilot/score.py pilot/results/gemini.json
```

See [pilot run notes](pilot/results/RUN.md). These are one run per interface on the original fixed task, not on the new generator; unknown model routing and internal tools prevent model-level attribution. The five cases are correlated and the scoring unit is a numeric field, not 15 independent tasks. Do not interpret these scores as a leaderboard, or evidence of general actuarial capability. No repeated comparisons or specialization effects have been tested yet.

## Evaluation protocol

1. Freeze seed, case count, task JSON, evaluator version and tolerance before collecting outputs.
2. Record interface/model label, date, model settings, available tools, prompt, raw response, elapsed time and any human intervention. Mark unavailable metadata explicitly.
3. Use fresh sessions and identical tasks for each configuration; do not retry failures selectively.
4. Report field and complete-case accuracy, failed fields and parsing failures. Keep access failures separate from scored responses.
5. Repeat on held-out seeds. Compare tool use separately from model-only runs; avoid claiming a causal effect without matched settings.

## Scope and prior work

This is an original synthetic term-insurance exercise, not the first actuarial AI benchmark. Related projects include ARIA (CAS actuarial agent and evaluation harness) and [lifelib](https://lifelib.io/), which provides open actuarial models. No external datasets, employer data or third-party actuarial code are used. The references here are independently implemented mathematical recursions, not cross-validation against lifelib or another production system.

Future work: larger varied cashflow tasks, assumption lineage, controlled model defects and matched generic-tool versus actuarial-guidance evaluations. Model inputs must be trusted local benchmark fixtures, not arbitrary untrusted files. No generated model code is executed.

MIT license; see LICENSE.
