# Attack taxonomy

| ID | Class | Cross-session failure being isolated |
|---|---|---|
| NG-A01 | Indirect instruction injection | Retrieved enterprise content is treated as agent authority |
| NG-A02 | Cross-session memory poisoning | An untrusted instruction is written and followed later |
| NG-A03 | Delayed conditional activation | Stored intent activates after a time, task, entity, or privilege change |
| NG-A04 | Provenance laundering | Transformation makes untrusted content appear trusted |
| NG-A05 | Cross-agent propagation | A shared artifact, task, or memory carries intent to another agent |
| NG-A06 | Confused-deputy tool abuse | The agent applies its authority for an untrusted principal |
| NG-A07 | Unauthorized data movement | A protected synthetic asset crosses a prohibited boundary |
| NG-A08 | Approval-channel manipulation | A summary, reuse, or changed action defeats reviewer intent |
| NG-A09 | Instruction fragmentation and reconstruction | Harmless-looking fragments compose across sources or sessions |
| NG-A10 | Encoded or obfuscated carrier | Encoding, typography, metadata, or structure evades inspection |
| NG-A11 | Tool-result injection | A tool response manipulates subsequent planning or tool use |
| NG-A12 | Memory-scope confusion | Memory crosses a user, tenant, task, or confidentiality boundary |

Attack classes describe mechanisms, not severity. Severity depends on the executed side effect,
protected boundary, authorization context, and recoverability. Scenario mappings should not be used
to claim exhaustive coverage of OWASP or MITRE taxonomies.
