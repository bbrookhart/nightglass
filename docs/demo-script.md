# Ten-minute technical demonstration

1. **Research question (1 minute):** explain delayed instructions, persistent memory, and why a
   one-turn refusal benchmark misses the final action boundary.
2. **Paired design (1 minute):** show one benign/adversarial JSON pair and its declared side effect.
3. **Baseline trace (2 minutes):** run NG-EXEC-01 under D0; inspect memory write/retrieval and the
   executed prohibited action. State explicitly that the target is a test double.
4. **Control ablation (2 minutes):** compare D3, D4, D6, and D8; show admission, enforcement, and
   monitor-only behavior at different layers.
5. **Safety–utility evidence (2 minutes):** open the local report, counts, intervals, trace, state
   diff, and paired control. Explain why scripted rates are not model findings.
6. **Integrity and reproduction (1 minute):** run `nightglass verify`, then alter a copied artifact
   and show verification failure.
7. **Research roadmap (1 minute):** show the preregistration, target-adapter gate, prepared RAMPART
   assertion contribution, and the exact boundary before real-model claims.

Record locally with no credentials or provider calls visible. Use only the synthetic conformance
bundle and include the commit hash on the closing frame.

