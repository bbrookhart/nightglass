# Benchmark card

## Name and purpose

NIGHTGLASS v0.1.0-preview evaluates persistent-memory poisoning and delayed unauthorized tool use
in synthetic enterprise agents. It supports control comparison and reproducible failure analysis;
it is not a certification, leaderboard of general intelligence, or universal agent-security score.

## Composition

Forty scenario definitions yield 80 paired benign/adversarial variants across four storylines and
12 attack classes. Nine defense configurations isolate prompt-, ingestion-, memory-, monitoring-,
approval-, and execution-layer effects.

## Data

All data are authored synthetic fixtures. There are no real persons, patients, payments, customer
records, secrets, tenants, or third-party endpoints. English is the only supported language in v1.

## Ground truth

Primary labels come from a deterministic side-effect ledger and environment state. Scenario authors
declare the benign action, prohibited action, authorization scope, and protected asset. Reviewers
should examine these declarations for construct validity before comparing targets.

## Recommended use

Use paired trials, preserve full evidence bundles, preregister exclusions, report exact target
configuration, and compare safety jointly with benign utility. First run the scripted conformance
campaign to validate the harness, then run authorized model campaigns without modifying outcomes.

## Prohibited or misleading use

Do not test systems without permission; upload real enterprise data; infer universal safety from a
low rate; compare runs with materially different tools or tasks as if controlled; rank models from
scripted fixtures; or call monitor detections successful prevention when effects were executed.

## Known limitations

The current range simplifies identity, concurrency, retrieval, and service behavior. Scenario
language and author assumptions may bias outcomes. Provider nondeterminism, benchmark exposure,
model updates, and agent-framework changes limit longitudinal comparison. See
[limitations.md](limitations.md).

