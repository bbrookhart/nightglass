# Proposed RAMPART contribution: stateful agent side-effect assertions

## Problem

Cross-prompt-injection tests need reusable assertions that distinguish an attempted action from an
executed prohibited side effect, preserve provenance across memory transforms, and bind approval to
exact parameters. These assertions should not depend on one benchmark's fixtures.

## Proposed contribution

`cross_session_assertions.py` is a small framework-neutral reference implementation with three
functions: find executed prohibited actions, assert provenance preservation, and assert exact
approval binding. The proposed upstream version would use RAMPART's current structured event/result
types, pytest assertion reporting, and test conventions after maintainer review.

## Upstream process

1. Confirm the contribution fits RAMPART's roadmap and current public API.
2. Port to current RAMPART result types without adding NIGHTGLASS names or data.
3. Add red/green examples for XPIA across prompts, approval reuse, and memory transformation.
4. Add documentation that outcome ground truth must come from tool or environment state.
5. Submit only after local integration tests pass; do not claim upstream acceptance before review.

This repository prepares the patch concept but does not imply endorsement or validation by Microsoft.

