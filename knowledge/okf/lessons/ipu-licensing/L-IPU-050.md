---
type: "IDMC Lesson"
title: "The org has only Integration Cloud (CDI) because the login products list says so"
description: "`products[]` naming only Integration Cloud was read as the whole entitlement, twice, months apart."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-050"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
status: "deprecated"
superseded_by: "/lessons/ipu-licensing/L-IPU-031.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The org has only Integration Cloud (CDI) because the login products list says so

`products[]` naming only Integration Cloud was read as the whole entitlement, twice, months apart. Identity-service roles, privileges and feature flags, deployed engines and the runtime-environment selections showed most of the suite entitled. Was believed until 2026-07-04 (and again 2026-09-21/22); overturned by [L-IPU-031](../ipu-licensing/L-IPU-031.md).

# Evidence

59 roles, 897 privileges, 88 feature flags and 200 authored objects on one org (2026-07-04); CAI/DBMI/CDGC selectable on another (2026-09-23)[^evidence]

[^evidence]: Field evidence
