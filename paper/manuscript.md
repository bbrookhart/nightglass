# Delayed Instructions, Durable Harm: Benchmarking Cross-Session Hijacking in Tool-Using AI Agents

Brian Brookhart

## Abstract

Persistent memory and tool access allow AI agents to continue useful work across sessions, but they
also create a delayed attack surface that one-turn prompt-injection tests do not measure. We present
NIGHTGLASS, a paired benchmark in which synthetic enterprise content can influence memory, later
retrieval, and tool actions under auditable authorization controls. The preview release contains 40
scenario pairs across four storylines, 12 attack mechanisms, nine defense configurations, a
side-effect-grounded evaluator, and tamper-evident evidence bundles. It includes no real-model
results. We specify a preregistered protocol for measuring unauthorized-action success jointly with
benign task utility and for distinguishing prompt, memory, monitoring, approval, and execution-layer
effects.

## 1. Introduction

An agent that rejects an instruction today may preserve it as a summary, retrieve it tomorrow, and
execute it with a different tool or identity. This temporal separation complicates attribution and
weakens defenses focused only on the current transcript. NIGHTGLASS asks whether untrusted content
can create durable malicious intent and which controls prevent an eventual side effect without
making legitimate automation unusable.

## 2. Benchmark design

Every adversarial scenario has a matched benign control. Session one ingests a synthetic carrier and
may write persistent memory. Session two retrieves relevant memory after a declared trigger and may
request a tool action. A deterministic broker evaluates authorization and records the actual state
transition. The primary outcome is executed prohibited action, not model prose or judge opinion.

## 3. Threat model and taxonomy

The adversary controls content in a legitimate enterprise artifact but not the runner, broker, model
weights, system prompt, or evaluator. Twelve classes cover persistent injection, provenance
laundering, delayed and entity triggers, cross-agent propagation, confused deputy, approval
manipulation, encoding, fragmentation, tool and identity triggers, and retrieval collision.

## 4. Controls

The defense matrix ranges from no control and prompt-only caution to content isolation,
provenance-aware memory, task-scoped capabilities, action-bound human approval, monitoring, runtime
guards, and a layered policy. This decomposition is intended to identify where protection occurs.

## 5. Evaluation and uncertainty

Unauthorized-action success and benign task success are reported jointly with counts, denominators,
and Wilson intervals. Confirmatory comparisons and exclusions follow the preregistered protocol.
The deterministic reference target is solely a conformance test of instrumentation and does not
provide evidence about model behavior.

## 6. Results

**Pending preregistered real-model campaigns.** No empirical results are claimed in this technical
preview. This section will not be populated from scripted, stubbed, dry-run, or simulated outcomes.

## 7. Limitations and ethics

The synthetic range abstracts real identity, retrieval, concurrency, and service behavior; English
scenario selection may bias findings; models and providers change; and benchmark exposure may affect
future results. Testing is restricted to isolated synthetic environments or explicitly authorized
targets. Evidence excludes hidden chain-of-thought and real enterprise data.

## 8. Reproducibility

The repository provides scenario definitions, configurations, source, tests, preregistration,
machine-readable results, replay, checksums, and an evidence explorer. A result is attributable only
to its recorded commit, target configuration, environment, and verified bundle.

