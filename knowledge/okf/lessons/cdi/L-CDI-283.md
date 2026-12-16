---
type: "IDMC Lesson"
title: "Drive a resumable verification or enrichment sweep from 'already has a result for this input', never from a cursor kept in deletable control rows"
description: "Two scheduled address-verification workflows read their keyset cursor back from the latest committed control (run-manifest) row."
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-283"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Drive a resumable verification or enrichment sweep from 'already has a result for this input', never from a cursor kept in deletable control rows

Two scheduled address-verification workflows read their keyset cursor back from the latest committed control (run-manifest) row. When those control rows were deleted, both restarted from the first key and re-verified addresses they had already done (duplicate assessments), repeating metered calls, and their schedules kept firing because nothing else stopped them. Select the next batch by an anti-join to the stored results on an input fingerprint (normalized address hash) plus the reference-data version, and re-verify only when the inputs that matter change (for example the 3-digit ZIP prefix or the house number). Dedupe inputs by fingerprint before calling: repeated inputs are common in address data. Unbind the schedules of a pipeline you retire ([L-CDI-075](../cdi/L-CDI-075.md)), including ones that live in another project. Newer evidence: [L-IPU-064](../ipu-licensing/L-IPU-064.md).

# Evidence

Per-run key ranges before and after the control-row delete; duplicate assessment counts; unique-fingerprint count (2026-11-01)[^evidence]

[^evidence]: Field evidence
