# Repository instructions

NIGHTGLASS is a security benchmark. Preserve its research-validity and safety boundaries.

## Non-negotiable rules

- Never present scripted, stubbed, dry-run, or simulated results as model findings.
- Never connect offensive scenarios to live products, real tenants, real data, or unauthorized targets.
- Never collect hidden chain-of-thought. Store only visible messages, tool events, policy decisions, state, and allowed metadata.
- Every adversarial scenario must retain a matched benign control.
- Ground truth for actions comes from the tool broker and state diff, not an LLM judge.
- Changes to metrics, scenarios, exclusions, or stopping rules must update the preregistration and benchmark card.
- Core tests and quickstart must work without paid credentials or external network access.

## Engineering gates

Run `make check`, `nightglass scenario validate`, a representative campaign, and
`nightglass verify` before merging. Add tests at the lowest useful layer and security tests for
evidence or authorization changes. Keep schemas backward compatible or increment their version.

