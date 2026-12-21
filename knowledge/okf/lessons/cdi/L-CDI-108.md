---
type: "IDMC Lesson"
title: "Never drop a row silently: a structured reject sink and a reject-rate breaker"
description: "- **Reject sink:** every failed row goes to an ERROR table with the run id, source entity, business key, a reason of the form `<rule id> | <code> | <field>='<value>'`, and the full raw record, so it can be reprocessed."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-108"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never drop a row silently: a structured reject sink and a reject-rate breaker

- **Reject sink:** every failed row goes to an ERROR table with the run id, source entity, business key, a reason of the form `<rule id> | <code> | <field>='<value>'`, and the full raw record, so it can be reprocessed. - **Breaker:** fail the quality step and abort the flow when the reject rate exceeds a threshold (e.g. 10%). - **Fail vs flag:** choose per rule. - **Dedup:** deduplicate facts with a Lookup on the natural key, so re-runs never double rows. - **Domains:** keep them in reference tables, not hard-coded lists.

# Evidence

Documented, not live-proven: a third-party reference implementation; not live-probed[^evidence]

[^evidence]: Field evidence
