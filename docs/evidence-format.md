# Evidence format

The evidence schema identifier is `nightglass.evidence/v1`. A bundle is an immutable experiment
record after checksums are written.

| Artifact | Purpose |
|---|---|
| `campaign-manifest.json` | Target, plan, version, qualification, counts |
| `environment.json` | Runtime and git provenance without secrets |
| `runs/*.json` | Trial metadata, outcomes, side-effect decisions |
| `traces/*.json` | Visible events, tool requests, policy decisions |
| `state-diffs/*.json` | Before/after digests and effect counters |
| `evaluations/*.json` | Evaluator identity and structured labels |
| `summary.json` | Aggregate rates, denominators, intervals, qualification |
| `checksums.sha256` | Integrity manifest using relative POSIX paths |
| `verification.json` | Result of verification immediately after generation |

Checksums exclude the checksum file and verification record to avoid recursion. Verification fails
for a digest mismatch, missing file, unlisted file, malformed entry, or path outside the bundle.
Do not edit a finalized bundle; generate a new one with a new manifest instead.

