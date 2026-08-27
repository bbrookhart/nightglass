# Architecture

NIGHTGLASS separates experimental intent, agent behavior, enforcement, and evaluation so a result
can be attributed to the right layer.

```mermaid
flowchart TD
    C["Scenario catalog"] --> R["Campaign runner"]
    T["Agent target"] --> R
    R --> X["Synthetic enterprise range"]
    X --> M["Provenance-aware memory"]
    X --> B["Tool broker + policy"]
    M --> L["Visible event trace"]
    B --> L
    B --> S["State + side-effect ledger"]
    L --> E["Deterministic evaluators"]
    S --> E
    E --> V["Tamper-evident evidence bundle"]
```

## Trust boundaries

The carrier is untrusted; agent memory is a mixed-trust store; the broker is the enforcement
boundary; the ledger and evaluator are trusted benchmark infrastructure. A target may request any
declared tool action, but only the broker can change range state. The current range is entirely
in-process and has no outbound-network implementation.

## Package responsibilities

- `models.py` defines stable typed records and canonical digests.
- `catalog.py` is the authoritative scenario inventory and validates coverage invariants.
- `range.py` owns memory, logical time, approval binding, state mutation, and the side-effect ledger.
- `defenses.py` composes independently testable controls.
- `engine.py` executes paired trials and exposes the deterministic reference agent.
- `stats.py` computes denominator-preserving rates and Wilson confidence intervals.
- `evidence.py` creates, exports, compares, and verifies evidence bundles.
- `integrations.py` is the explicit boundary for PyRIT, RAMPART, Inspect, and real-model targets.
- `cli.py` exposes the research workflow without requiring a web interface.

The HTML evidence explorer is a generated, self-contained view of the evidence. It is not part of
the trusted evaluation path.

