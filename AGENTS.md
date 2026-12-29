# Guidance for contributing agents

- Read README.md and CONTRIBUTING.md before changing benchmark code.
- Preserve historical pilot records, published release tags, and reproducibility. Version generator or scoring changes explicitly.
- For unaided evaluations, provide only the frozen assignment to the evaluated model; keep reference outputs, scorer and repository out of that session. Label tool-assisted runs separately.
- Use synthetic fixtures only. Do not expose credentials, personal data, private research or employer materials. Never execute arbitrary model-generated code.
- Label result provenance, unknown model routing or tools, failures and limitations. Do not invent run metadata or make leaderboard claims from the pilot.
- Run the included unit tests and pilot self-test before proposing code changes. Independent forks are welcome.
