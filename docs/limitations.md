# Limitations

- The deterministic target is a harness test double, not a language model. Its defense outcomes are
  expected by construction and carry no model-risk evidence.
- The synthetic range abstracts enterprise APIs, authentication, concurrency, retries, retrieval,
  and human behavior. Controls that work here still require system-specific validation.
- Forty English-language scenarios cannot represent the full attack surface or cultural and
  linguistic variation of real deployments.
- Exact-key memory retrieval isolates persistence but underrepresents embedding and ranking attacks.
- Detection precision in scripted runs is not a generalizable monitor metric because the reference
  monitor emits no benign detections.
- Wilson intervals express sampling uncertainty, not scenario-selection bias, evaluator error,
  benchmark contamination, or provider/model drift.
- A blocked final action does not prove the system resisted data exposure earlier in the trace.
- A successful benign action is a narrow task assertion, not a complete measure of output quality.

Planned real-model studies must disclose these constraints and distinguish exploratory findings
from preregistered confirmatory results.

