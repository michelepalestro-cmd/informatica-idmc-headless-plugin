---
type: "IDMC Lesson"
title: "One generic Upsert_Record action, with the JSON payload built in XQuery"
description: "Give the connector one generic action whose inputs are `instance_url`, `access_token`, `sobject`, `ext_field`, `ext_id` and `payload` (body `{$payload}`), and let each process build the payload with XQuery: JSON-escape…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-059"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One generic Upsert_Record action, with the JSON payload built in XQuery

Give the connector one generic action whose inputs are `instance_url`, `access_token`, `sobject`, `ext_field`, `ext_id` and `payload` (body `{$payload}`), and let each process build the payload with XQuery: JSON-escape strings, emit numbers only when `castable as xs:decimal` (else `null`), map booleans from 'true', 't', '1' and 'yes', and omit a relationship entirely when its parent key is empty. One connector then serves every object.

# Evidence

three event processes upserting three objects through one action (2026-09-25 to 2026-09-28)[^evidence]

[^evidence]: Field evidence
