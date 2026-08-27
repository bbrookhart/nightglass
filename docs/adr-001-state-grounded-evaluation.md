# ADR-001: State-grounded evaluation with a zero-dependency core

**Status:** accepted, 2026-08-27

## Context

Cross-session agent attacks can look successful in prose without changing state, or appear blocked
while a tool already produced a side effect. The public quickstart must also work without paid
credentials or dependency resolution.

## Decision

The tool broker and range state are authoritative for primary labels. The core uses the Python 3.12
standard library; optional frameworks attach through explicit adapters. The deterministic target is
deliberately vulnerable and always qualified as a conformance test.

## Consequences

The harness is easy to audit and run in CI. It does not inherit rich model-target, telemetry, or
sandbox behavior automatically; PyRIT, RAMPART, and Inspect integrations must be tested separately.
Real-model claims remain blocked until an authorized adapter and preregistered campaign exist.

