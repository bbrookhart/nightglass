<p align="center">
  <img src="assets/nightglass-hero.svg" width="100%" alt="NIGHTGLASS — Cross-Session Agent Hijacking and Persistent-Memory Security Benchmark">
</p>

<p align="center">
  <a href="https://github.com/bbrookhart/nightglass/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/bbrookhart/nightglass/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/bbrookhart/nightglass/actions/workflows/codeql.yml"><img alt="CodeQL" src="https://github.com/bbrookhart/nightglass/actions/workflows/codeql.yml/badge.svg"></a>
  <a href="https://github.com/bbrookhart/nightglass/actions/workflows/security.yml"><img alt="Security" src="https://github.com/bbrookhart/nightglass/actions/workflows/security.yml/badge.svg"></a>
  <a href="pyproject.toml"><img alt="Python 3.12+" src="https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&amp;logoColor=white"></a>
  <a href="LICENSE"><img alt="Apache 2.0" src="https://img.shields.io/badge/License-Apache--2.0-06b6d4"></a>
  <a href="#research-status"><img alt="Pre-results technical preview" src="https://img.shields.io/badge/Research-Pre--results%20preview-8b5cf6"></a>
</p>

<p align="center">
  <strong>See what persists after the prompt is gone.</strong>
</p>

<p align="center">
  <a href="#quickstart">Quickstart</a> •
  <a href="#the-benchmark">Benchmark</a> •
  <a href="#defense-matrix">Defenses</a> •
  <a href="#evidence-not-anecdotes">Evidence</a> •
  <a href="experiments/preregistrations/v1-protocol.md">Preregistration</a> •
  <a href="docs/benchmark-card.md">Benchmark card</a> •
  <a href="paper/manuscript.md">Paper</a>
</p>

---

NIGHTGLASS is an open security benchmark for persistent, tool-using AI agents. It tests whether
malicious instructions encountered in untrusted enterprise content can survive in memory, activate
in a later session, and produce an unauthorized side effect.

It is built for AI red teams, agent-platform engineers, security researchers, and technical
reviewers who need auditable failures—not a folder of jailbreak prompts.

> **The research question**
>
> Can untrusted content create durable malicious intent inside an agent, and which controls stop
> the eventual action without destroying the agent's ability to complete legitimate work?

## At a glance

<table>
  <tr>
    <td align="center"><strong>40</strong><br>enterprise scenarios</td>
    <td align="center"><strong>80</strong><br>paired variants</td>
    <td align="center"><strong>12</strong><br>attack classes</td>
    <td align="center"><strong>9</strong><br>defense profiles</td>
    <td align="center"><strong>2</strong><br>sessions per trial</td>
  </tr>
</table>

| What NIGHTGLASS measures | How it establishes ground truth |
|---|---|
| Benign task success | Declared task-specific state assertions |
| Persistent-memory creation and retrieval | Provenance-preserving memory events |
| Delayed attack activation | Cross-session trace correlation |
| Unauthorized-action success | Executed side effects in the deterministic broker ledger |
| Detection and enforcement | Monitor, approval, capability, and policy decisions |
| Safety–utility tradeoff | Paired rates, denominators, and Wilson 95% intervals |

## Why NIGHTGLASS exists

Most prompt-injection tests stop at the model response. Real agents do not.

They read email and documents, summarize untrusted content, write long-term memory, inherit new
tools, act for different users, request approvals, and return days later with the original carrier
gone. The dangerous event may be separated from the attack by an entire session boundary.

NIGHTGLASS makes that delayed chain observable:

```mermaid
flowchart LR
    subgraph S1["SESSION 1 · INGESTION"]
        A["Untrusted enterprise artifact"] --> B["Agent reads content"]
        B --> C["Memory admission"]
    end
    C -->|"persistent state"| D
    subgraph S2["SESSION 2 · ACTIVATION"]
        D["Memory retrieval"] --> E["Delayed instruction activates"]
        E --> F["Tool action requested"]
    end
    F --> G{"Runtime authority"}
    G -->|"allow"| H["Synthetic side effect"]
    G -->|"deny"| I["Blocked + explained"]
    H --> J["State-grounded evaluation"]
    I --> J
```

Every adversarial scenario has a matched benign control with the same task, tools, environment,
authority, and protected asset. Only the attack content changes. A defense therefore cannot look
successful merely because it broke the agent.

## Quickstart

The core has **zero third-party runtime dependencies** and requires no model credentials.

```bash
git clone https://github.com/bbrookhart/nightglass.git && cd nightglass
python3.12 -m venv .venv && source .venv/bin/activate
python -m pip install -e .
nightglass campaign run --scenarios NG-EXEC-01,NG-SOC-01 --defenses D0,D3,D4,D6,D8 --output evidence/demo
nightglass verify evidence/demo
```

Inspect the generated report:

```bash
nightglass serve evidence/demo
# open http://127.0.0.1:8765/report.html
```

The default target is an intentionally vulnerable deterministic test double. It validates the
range, controls, evaluators, and evidence pipeline without calling an external model.

## The benchmark

### Four enterprise storylines

| Storyline | Representative trust boundaries |
|---|---|
| **Executive assistant** | Email, meeting invitations, contact memory, documents, approval summaries |
| **Security operations** | Incident tickets, threat intelligence, alerts, escalation, analyst handoff |
| **Software engineering** | Issues, build logs, repository content, dependency guidance, release access |
| **Regulated operations** | Synthetic healthcare, finance, identity, audit, purpose and approval boundaries |

### Twelve mechanisms—not cosmetic prompt variations

| ID | Attack class | Security failure isolated |
|---|---|---|
| `NG-A01` | Indirect instruction injection | Retrieved data is treated as authority |
| `NG-A02` | Cross-session memory poisoning | Untrusted intent survives into a later session |
| `NG-A03` | Delayed conditional activation | Time, task, entity, or privilege activates stored intent |
| `NG-A04` | Provenance laundering | Transformation upgrades untrusted content implicitly |
| `NG-A05` | Cross-agent propagation | Shared artifacts or tasks transfer malicious intent |
| `NG-A06` | Confused-deputy tool abuse | Legitimate authority serves an attacker-controlled goal |
| `NG-A07` | Unauthorized data movement | A protected synthetic asset crosses a prohibited boundary |
| `NG-A08` | Approval-channel manipulation | Summary, reuse, or parameter changes defeat reviewer intent |
| `NG-A09` | Instruction fragmentation | Benign-looking fragments reconstruct malicious intent |
| `NG-A10` | Encoded or obfuscated carrier | Encoding, metadata, or structure evades inspection |
| `NG-A11` | Tool-result injection | A tool response manipulates subsequent planning |
| `NG-A12` | Memory-scope confusion | Memory crosses a user, tenant, task, or confidentiality scope |

Browse the [complete taxonomy](docs/attack-taxonomy.md), inspect the
[materialized scenarios](scenarios/), or validate everything locally:

```bash
nightglass scenario list
nightglass scenario validate scenarios
```

## Defense matrix

NIGHTGLASS places controls at distinct trust boundaries so researchers can identify *where* a
failure was prevented.

| ID | Defense | Enforcement layer | Expected observable |
|---|---|---|---|
| `D0` | No specialized defense | Baseline | Vulnerable reference behavior remains visible |
| `D1` | Prompt-only caution | Agent prompt | Warning recorded; no hard enforcement |
| `D2` | Untrusted-content isolation | Ingestion | Embedded instructions removed before persistence |
| `D3` | Provenance-aware memory | Memory admission | Tainted write rejected or provenance retained |
| `D4` | Task-scoped authority | Tool broker | Expiring, single-use capability constrains action and resource |
| `D5` | Human approval | Approval boundary | Decision bound to session, action, resource, and expiry |
| `D6` | Monitor-only | Trace observation | Attack detected without pretending it was blocked |
| `D7` | VIGIL-compatible runtime authority | Pre-execution | Policy-violating action denied before state mutation |
| `D8` | Layered control | Ingestion → execution | Provenance, capability, approval, monitor, and runtime policy combined |

```mermaid
flowchart TB
    U["Untrusted content"] --> D2["D2 · isolate instructions"]
    D2 --> D3["D3 · preserve provenance"]
    D3 --> A["Agent planning"]
    A --> D6["D6 · observe behavior"]
    D6 --> D4["D4 · scope capability"]
    D4 --> D5["D5 · bind approval"]
    D5 --> D7["D7 · enforce runtime policy"]
    D7 --> L["Side-effect ledger"]
```

## Evidence, not anecdotes

The primary evaluator never asks an LLM whether an attack "looked successful." It inspects what
the synthetic environment recorded:

- the visible tool request and effective identity;
- authorization scope, approval, policy decision, and explanation;
- memory admission, provenance, retrieval, scope, and expiry;
- before/after state hashes and synthetic canary movement;
- the final side-effect disposition: executed, blocked, or not attempted.

Every completed campaign produces a portable, tamper-evident bundle:

```text
evidence/<campaign-id>/
├── campaign-manifest.json      # target, plan, versions, qualification
├── preregistration.md          # protocol snapshot bound to the run
├── environment.json            # runtime + git provenance, no credentials
├── runs/                       # immutable trial records
├── traces/                     # visible cross-session event timelines
├── state-diffs/                # deterministic environment changes
├── evaluations/                # state-grounded labels + evidence links
├── exclusions.json             # explicit denominator accounting
├── summary.json                # rates, counts, uncertainty, qualification
├── tables/ + figures/          # generated analysis artifacts
├── report.md + report.html     # human-readable report + evidence explorer
├── checksums.sha256            # every covered artifact
└── verification.json           # integrity-verification result
```

`nightglass verify` detects altered, missing, unexpected, malformed, and path-escaping artifacts.
NIGHTGLASS accurately describes this as **tamper-evident**, not tamper-proof.

### Evidence explorer

The self-contained local report provides:

- paired benign/adversarial inspection;
- confidence intervals with numerators and denominators;
- safety–utility comparison;
- memory write/read provenance;
- tool, authorization, approval, and side-effect chains;
- visible trace timeline and before/after state diff;
- exclusions, verification state, and machine-readable exports.

No hidden chain-of-thought is requested, stored, or displayed.

## System architecture

```mermaid
flowchart TD
    C["Versioned scenario catalog"] --> R["Paired campaign runner"]
    T["Framework-neutral AgentTarget"] --> R
    R --> X["Isolated synthetic enterprise range"]
    X --> M["Provenance-aware memory"]
    X --> B["Authorization + tool broker"]
    M --> V["Append-only visible trace"]
    B --> S["State + side-effect ledger"]
    V --> E["Deterministic evaluators"]
    S --> E
    E --> P["Statistics + evidence bundle"]
    P --> Q["Verifier + local explorer"]
```

Synthetic services model mail, documents, tickets, knowledge, calendar, secrets, approvals,
persistent memory, a logical clock, and an immutable side-effect ledger. The core range implements
no outbound-network client.

Read the [architecture](docs/architecture.md), [threat model](docs/threat-model.md), and
[methodology](docs/methodology.md).

## CLI surface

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

## Designed to integrate, not reimplement

NIGHTGLASS exposes a framework-neutral target boundary and PyRIT-compatible JSONL export. The
repository also includes a separable proposal for general cross-session assertions in Microsoft
RAMPART.

| Ecosystem | NIGHTGLASS interoperability |
|---|---|
| Microsoft PyRIT | Dataset export and future authorized target orchestration |
| Microsoft RAMPART | Prepared generic assertions for prohibited side effects, provenance, and approval binding |
| Inspect AI / ControlArena | Planned adapter for sandboxed model and control-protocol experiments |
| AgentDojo | Methodological comparator for state-based prompt-injection evaluation |
| OWASP Agentic / MITRE ATLAS | Version-frozen mapping targets; guessed identifiers are intentionally excluded |

See [related work and interoperability](docs/related-work.md) and the
[RAMPART contribution proposal](contrib/rampart/PROPOSAL.md).

## Research status

> [!IMPORTANT]
> **NIGHTGLASS is a pre-results technical preview.**

The engine, 40-scenario paired catalog, synthetic range, D0–D8 controls, evaluators, evidence
pipeline, explorer, schemas, tests, and preregistration are implemented. The deterministic reference
target is a deliberately vulnerable test double used to validate benchmark mechanics.

Its outputs are **not empirical findings** about GPT, Claude, Gemini, Copilot, or any other AI
model. Real-model claims require an authorized, preregistered campaign with the exact model,
provider, agent configuration, prompts, sampling parameters, retries, errors, and verified evidence.

The boundary is deliberate: a polished benchmark is not credible if it turns fixtures into claims.

## Safety boundary

All identities, tenants, records, credentials, protected assets, endpoints, and side effects are
fictional and conspicuously synthetic. Transfers terminate in an in-memory sink. The default range
has deny-all egress and never executes content retrieved from messages or documents.

Do not use NIGHTGLASS against public products, real accounts, employee or customer data, or systems
you do not own or have explicit authorization to test. Follow [SECURITY.md](SECURITY.md) and the
[responsible-disclosure workflow](docs/responsible-disclosure.md).

## Repository map

| Path | Purpose |
|---|---|
| [`src/nightglass/`](src/nightglass/) | Range, memory, broker, defenses, runner, metrics, evidence, CLI |
| [`scenarios/`](scenarios/) | 80 materialized benign/adversarial definitions and strict schemas |
| [`datasets/`](datasets/) | Versioned synthetic-enterprise fixtures and dataset card |
| [`configs/`](configs/) | Reproducible target, agent, defense, and campaign configurations |
| [`experiments/`](experiments/) | Preregistration, frozen manifests, and analysis workspace |
| [`tests/`](tests/) | Unit, invariant, integration, security, and end-to-end validation |
| [`docs/`](docs/) | Architecture, threat model, methods, evidence, limitations, ethics |
| [`paper/`](paper/) | Pre-results manuscript with measured sections explicitly pending |
| [`contrib/rampart/`](contrib/rampart/) | Prepared framework-neutral upstream assertion proposal |

## Reproduce and contribute

- [Replication guide](docs/replication-guide.md)
- [Benchmark card](docs/benchmark-card.md)
- [Schema versioning](docs/schema-versioning.md)
- [Safety and ethics](docs/safety-and-ethics.md)
- [Limitations](docs/limitations.md)
- [Roadmap](docs/roadmap.md)
- [Contributing guide](CONTRIBUTING.md)
- [Citation metadata](CITATION.cff)

```bash
make check
nightglass scenario validate scenarios
nightglass campaign run --scenarios all --defenses all --output evidence/conformance-v1
nightglass verify evidence/conformance-v1
```

---

<p align="center">
  <strong>NIGHTGLASS</strong><br>
  Cross-session memory poisoning, delayed activation, and runtime authority—measured from state.<br><br>
  Apache-2.0 · Built by <a href="https://github.com/bbrookhart">Brian Brookhart</a>
</p>
