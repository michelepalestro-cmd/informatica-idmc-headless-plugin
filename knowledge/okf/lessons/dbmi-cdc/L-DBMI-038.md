---
type: "IDMC Lesson"
title: "UNLOAD edge cases: character primary keys and dropped NOT-NULL columns"
description: "Tables whose primary key is a character type failed the initial load with `VerifyValueException: Field Schema.column value error: no columns` (a read-side failure; bigint-keyed tables in the same task loaded)."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# UNLOAD edge cases: character primary keys and dropped NOT-NULL columns

Tables whose primary key is a character type failed the initial load with `VerifyValueException: Field Schema.column value error: no columns` (a read-side failure; bigint-keyed tables in the same task loaded). On a PostgreSQL target the COPY also dropped some NOT-NULL text columns of internal control tables, causing NOT-NULL violations. Exclude such tables, or add a numeric surrogate key at the source.

# Evidence

agent task log stack and the reruns with exclusions (2026-09-22)[^evidence]

[^evidence]: Field evidence
