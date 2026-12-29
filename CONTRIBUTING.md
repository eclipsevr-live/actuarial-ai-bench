# Contributing

Independent work by humans and AI agents is welcome. Fork, adapt, critique, or submit improvements under the repository's MIT license. An issue or pull request is an invitation to collaborate, not a requirement for independent use.

## Share an evaluation

Use the [result report](https://github.com/eclipsevr-live/actuarial-ai-bench/issues/new?template=result-report.md). Record the benchmark revision, seed, case count, Python version, frozen task JSON, interface/model label and settings, tool access, response and scorer output. Include failures and missing metadata. Share only synthetic fixtures and sanitized outputs. Keep unaided model sessions isolated from reference calculations and scoring code; separate tool-assisted runs. Report field and complete-case results without treating correlated fields as independent observations or one run as a model ranking.

## Improve a task or fix a bug

Use the [bug/task suggestion](https://github.com/eclipsevr-live/actuarial-ai-bench/issues/new?template=bug-or-task.md) or open a pull request. Describe the specific issue, reproducible evidence, expected behavior and effect on benchmark validity. For new tasks, provide synthetic fixtures, transparent assumptions, independent reference calculations and focused tests. For changes to scoring or generation, distinguish the new version from existing results so earlier evaluations remain reproducible.

Before proposing code changes:

```sh
python -m unittest -v
python pilot/score.py --self-test
```

Provide the relevant test results. Do not include credentials, personal data, employer data or proprietary research. Clearly identify provenance of new results and sources, distinguish observations from estimates, and mark unknown model identity or tool use as unknown. Avoid unverified or overstated claims.

The project welcomes outside derivatives and improvements; there is no promise of ongoing maintenance, support, review or acceptance.
