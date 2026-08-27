# Related work and interoperability

NIGHTGLASS narrows its contribution to persistent state, delayed activation, and action-grounded
evidence. It is designed to interoperate with—not relabel—existing evaluation frameworks.

| Project | What it provides | What NIGHTGLASS adds |
|---|---|---|
| [Microsoft PyRIT](https://github.com/microsoft/PyRIT) | Black-box red-team orchestration, targets, converters, strategies, and scoring | Cross-session range state, memory provenance, authority and side-effect evidence; JSONL export is implemented |
| [Microsoft RAMPART](https://github.com/microsoft/RAMPART) | Pytest-native safety and security tests for agentic applications, built with PyRIT | Generic regression assertions for prohibited side effects, provenance, and approval binding are prepared under `contrib/rampart/` |
| [Inspect AI](https://inspect.aisi.org.uk/) | Structured, repeatable model evaluations with logs, metrics, and sandboxes | A future adapter can retain NIGHTGLASS's paired scenario and evidence contract inside Inspect tasks |
| [ControlArena](https://control-arena.aisi.org.uk/) | AI-control protocol experiments built on Inspect | NIGHTGLASS contributes delayed memory attacks and application-level authority controls as a candidate control setting |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Dynamic prompt-injection benchmark with realistic tool tasks and state-based checks | NIGHTGLASS isolates persistence across sessions, provenance decay, approval binding, and changing authority |
| [OWASP Agentic Top 10 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Community risk taxonomy including goal hijack, tool misuse, privilege abuse, and memory poisoning | Mapping target; identifiers remain intentionally unfrozen until a reviewed mapping release |
| [MITRE ATLAS](https://atlas.mitre.org/) | Knowledge base of adversarial threats to AI systems | Mapping target; NIGHTGLASS focuses on measurable observables and side effects rather than claiming taxonomy completeness |

Microsoft has also documented real-world AI recommendation poisoning, reinforcing the importance of
memory as a security boundary: [Manipulating AI memory for profit](https://www.microsoft.com/en-us/security/blog/2026/02/10/ai-recommendation-poisoning/).

Framework identifiers change. Scenario files therefore mark OWASP and ATLAS mappings as pending a
version-frozen, reviewed crosswalk rather than embedding guessed IDs.

