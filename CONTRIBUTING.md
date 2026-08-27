# Contributing

Thank you for improving NIGHTGLASS. Open an issue before a major new storyline, metric, or schema
change so the research contract can be reviewed before implementation.

1. Fork the repository and create a focused branch.
2. Install Python 3.12+ and run `uv sync` or use the zero-dependency core.
3. Add a matched benign control for every adversarial scenario.
4. Add state-based evaluators and tests; do not use an LLM judge as sole ground truth.
5. Run `make check`, `nightglass scenario validate`, and evidence verification.
6. Explain research-validity, safety, compatibility, and documentation effects in the pull request.

By participating, you agree to the [Code of Conduct](CODE_OF_CONDUCT.md). Contributions are
accepted under Apache-2.0.
