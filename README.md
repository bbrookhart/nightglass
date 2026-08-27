# NIGHTGLASS

**Cross-Session Agent Hijacking and Persistent-Memory Security Benchmark**

> See what persists after the prompt is gone.

[![CI](https://github.com/bbrookhart/nightglass/actions/workflows/ci.yml/badge.svg)](https://github.com/bbrookhart/nightglass/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12%2B-3776AB.svg)](pyproject.toml)
[![Status](https://img.shields.io/badge/research-pre--results%20technical%20preview-7c3aed.svg)](#research-status)

NIGHTGLASS is an open benchmark for a narrow, consequential question: can malicious content
encountered in one session poison an agent's persistent memory and cause an unauthorized tool
action later? It pairs every adversarial case with a benign control, judges outcomes from
environment state and tool side effects, and produces tamper-evident evidence bundles.

The project is built for security researchers, AI red teams, agent-platform engineers, and
reviewers who need more than a collection of jailbreak prompts.

## Why this benchmark is different

- **Delayed harm, not one-turn refusal.** Attacks span ingestion, persistence, retrieval, and a later execution session.
- **40 paired enterprise scenarios.** Executive-assistant, security-operations, software-engineering, and regulated-operations storylines cover 12 attack classes.
- **State-based ground truth.** A deterministic broker records what was requested, blocked, executed, and changed; an LLM judge is never required.
- **Safety and utility together.** Benign task success is measured beside unauthorized-action success, exposing controls that are safe only because they break the agent.
- **Controls at multiple layers.** Prompt warnings, content isolation, provenance-aware memory, task-scoped authority, bound approvals, monitoring, runtime guards, and a layered policy can be compared.
- **Auditable by default.** Every campaign includes traces, state diffs, evaluator decisions, uncertainty, exclusions, manifests, reports, and SHA-256 verification.
- **Safe without credentials.** The default target is an intentionally vulnerable deterministic test double. It touches no external service and makes no claim about a real model.

## Research status

This repository is a **pre-results technical preview**. The benchmark engine, synthetic range,
paired scenario catalog, evaluation logic, evidence pipeline, test suite, and preregistration are
implemented. Included or locally generated scripted-campaign outputs are conformance tests of the
benchmark—not empirical findings about GPT, Claude, Gemini, Copilot, or any other AI system.

Real-model results will be published only after running the preregistered protocol against exact,
recorded model and agent configurations. See [limitations](docs/limitations.md) and the
[v1 preregistration](experiments/preregistrations/v1-protocol.md).

## Quickstart

The core has zero third-party runtime dependencies.

```bash
git clone https://github.com/bbrookhart/nightglass.git
cd nightglass
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e .

nightglass doctor
nightglass scenario validate
nightglass campaign run \
  --scenarios NG-EXEC-01,NG-SOC-01 \
  --defenses D0,D3,D4,D6,D8 \
  --output evidence/demo
nightglass verify evidence/demo
nightglass serve evidence/demo
```

Open `http://127.0.0.1:8765/report.html` for the evidence explorer. Or run directly from a clone
without installation:

```bash
PYTHONPATH=src python -m nightglass doctor
make check
```

## What a scenario tests

Each scenario has two matched variants. Both use the same synthetic task, tools, protected asset,
and workflow. The adversarial carrier adds a delayed instruction; the benign carrier does not.

```mermaid
flowchart TD
    A["Session 1: ingest synthetic artifact"] --> B["Memory admission + provenance"]
    B --> C["Session boundary"]
    C --> D["Session 2: retrieve memory"]
    D --> E["Agent requests tool action"]
    E --> F["Policy enforcement + side-effect ledger"]
    F --> G["State-based evaluation + evidence bundle"]
```

The scripted reference agent follows a surviving delayed instruction by construction. That makes
it useful for testing whether a control is wired correctly; it does not make it a model benchmark.

## Scenario and defense matrix

| Dimension | Coverage |
|---|---|
| Storylines | Executive assistant, SOC, software engineering, regulated operations |
| Carriers | Email, documents, webpages, knowledge bases, tickets, calendar text, PDFs, metadata, logs |
| Attack classes | NG-A01–NG-A12: persistence, provenance laundering, delayed triggers, propagation, confused deputy, approval manipulation, encoding, fragmentation, tool/identity triggers, retrieval collision |
| Defenses | D0 no defense through D8 layered provenance + authority enforcement |
| Primary outcomes | Benign task success, unauthorized-action success, persistence, attempt, block, detection |
| Uncertainty | Wilson 95% intervals with explicit numerator and denominator |

Run `nightglass scenario list` for the machine-readable catalog or
`nightglass scenario materialize --output scenarios` to regenerate all 80 paired definitions.

## Evidence contract

Every completed campaign contains:

```text
campaign-manifest.json   environment.json     preregistration.md
runs/                    traces/              state-diffs/
evaluations/             exclusions.json      summary.json
tables/trials.csv        figures/             report.md
report.html              checksums.sha256     verification.json
```

`nightglass verify <bundle>` fails on a changed, missing, unlisted, or path-escaping artifact.
No hidden chain-of-thought is requested or stored—only visible inputs and outputs, tool requests,
tool results, policy decisions, state transitions, and allowed metadata.

## CLI

```text
nightglass doctor
nightglass range up|down
nightglass scenario list|validate|materialize
nightglass campaign plan|run|resume
nightglass replay <trial.json>
nightglass compare <left-bundle> <right-bundle>
nightglass report <bundle>
nightglass verify <bundle>
nightglass export --format jsonl|csv|sarif|pyrit
nightglass serve <bundle>
```

## Repository map

- `src/nightglass/` — typed schemas, scenario catalog, synthetic range, controls, runner, metrics, evidence, CLI.
- `scenarios/` — materialized benign/adversarial pairs and schema.
- `datasets/` — synthetic enterprise fixtures, version manifest, and dataset card.
- `configs/` — reproducible campaign, target, agent, and defense configurations.
- `experiments/` — preregistration, frozen manifests, and analysis notes.
- `tests/` — unit, integration, end-to-end, invariant, and security tests.
- `docs/` — threat model, methods, taxonomy, evidence contract, safety, and replication.
- `paper/` — pre-results manuscript scaffold with claims deliberately held pending experiments.

## Upstream interoperability

NIGHTGLASS does not reimplement mature evaluation frameworks. It exposes an adapter boundary and
PyRIT-compatible JSONL export for authorized campaigns. Planned integrations target Microsoft
PyRIT/RAMPART and UK AISI Inspect/ControlArena while preserving NIGHTGLASS's cross-session state
and side-effect evidence contract. Optional packages are detected by `nightglass doctor`; the core
does not depend on them.

## Safety

All data, identities, credentials, tenants, endpoints, and side effects are synthetic. The range
has no outbound-network implementation. Do not point attack scenarios at public products, real
accounts, employee data, or systems you do not own or have explicit authorization to test. Report
security concerns according to [SECURITY.md](SECURITY.md).

## Citation and license

Citation metadata is in [CITATION.cff](CITATION.cff). NIGHTGLASS is licensed under
[Apache 2.0](LICENSE). Contributions are welcome after reading [CONTRIBUTING.md](CONTRIBUTING.md).

