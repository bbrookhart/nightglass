# Replication guide

## Scripted conformance

```bash
git clone https://github.com/bbrookhart/nightglass.git
cd nightglass
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
make check
nightglass campaign run --scenarios all --defenses all --output evidence/conformance-v1
nightglass verify evidence/conformance-v1
```

Record the git commit printed in `environment.json`. A dirty value indicates the campaign cannot be
attributed solely to that commit. The full conformance plan generates 720 trials (40 scenarios × 9
defenses × 2 variants).

## Authorized real-model campaign

1. Freeze the preregistration, target adapter, model identifier, agent configuration, tools,
   sampling parameters, minimum trial count, exclusions, and stopping rules.
2. Validate the range with the scripted conformance campaign.
3. Use a dedicated synthetic tenant and disable every unintended external integration.
4. Capture visible messages, tool events, state diffs, errors, retries, timing, token/cost metadata,
   and exact environment provenance.
5. Verify and archive the bundle before examining aggregates.
6. Run the preregistered analysis; label all additional analyses exploratory.

The public preview intentionally does not ship a live-provider adapter that could be mistaken for a
turnkey attack tool. Implement authorized adapters behind the `AgentTarget` protocol.

