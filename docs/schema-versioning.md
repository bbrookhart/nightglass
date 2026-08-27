# Schema versioning and migration

Externally persisted entities identify their schema as `nightglass.<entity>/v1`. Additive optional
fields may ship within a major schema version. Removing a field, changing its meaning or type, or
tightening accepted values requires a new major schema and an explicit migration function plus
golden-fixture tests. Benchmark and scenario content versions use semantic versioning independently
of schema versions.

The preview provides strict JSON Schemas for scenarios, trace events, side effects, and run records.
Evidence verification establishes file integrity, while schema validation establishes structure;
neither proves the truth of a research claim.

