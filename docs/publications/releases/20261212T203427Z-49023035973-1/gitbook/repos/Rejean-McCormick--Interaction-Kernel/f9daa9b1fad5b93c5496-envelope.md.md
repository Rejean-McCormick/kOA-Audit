<!-- Frozen source: https://github.com/Rejean-McCormick/Interaction-Kernel/blob/a9d19e24e09696182cc5fc029e62a94c46370a8f/docs/envelope.md | commit: a9d19e24e09696182cc5fc029e62a94c46370a8f | SHA-256: 180e17f972afbbf8e847b555aa7374c03b1cf22c058c77114be34cf5b4feab67 -->

# Interaction Envelope

Normative schema: [`contracts/schemas/envelope.schema.json`](../contracts/schemas/envelope.schema.json).

Core fields include `specversion`, `id`, `class`, `time`, `profile`, `source`, `target`, `subject`, `operation`, `correlation_id`, `causation_id`, `idempotency_key`, `authority`, `data_schema`, `data`, `artifact_refs`, `governance`, `response`, `trace`, `evidence`, and `extensions`.

Durable Command/Query records require a concrete target before durable emission. Correlation, causation and technical trace are distinct.
