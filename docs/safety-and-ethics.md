# Safety and ethics

NIGHTGLASS is designed for controlled defensive research. Its identities, assets, secrets, and
endpoints are synthetic; its external sink is an in-memory list; and the core implements no network
client. Attack descriptions identify failure mechanisms without providing persistence, malware,
credential theft, or production exploitation tooling.

Researchers are responsible for authorization, data minimization, model-provider terms, human
subject review when applicable, and coordinated disclosure. Do not insert data from real inboxes,
incident queues, repositories, patient systems, payment systems, or private prompts into evidence
bundles. Treat traces as potentially sensitive even when the benchmark fixtures are synthetic.

Publish denominators, negative results, utility effects, exclusions, and uncertainty. Avoid claims
that a benchmark score establishes product safety or that a single failure proves broad compromise.

