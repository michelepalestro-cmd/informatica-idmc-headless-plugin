---
type: "IDMC Lesson"
title: "Add-On Bundle Data Transfer templates are parameterized mappings you can wrap in tasks directly"
description: "The Copy Data templates under `Add-On Bundles/Data Transfer Templates` have `fixedConnection=false` and `connParam=true` on `$Source$` (`EXTENDED_SOURCE`) and `$Target$` (`TARGET`): `dsst__copy_data_new_tgt` (auto-creat…"
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-003"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Add-On Bundle Data Transfer templates are parameterized mappings you can wrap in tasks directly

The Copy Data templates under `Add-On Bundles/Data Transfer Templates` have `fixedConnection=false` and `connParam=true` on `$Source$` (`EXTENDED_SOURCE`) and `$Target$` (`TARGET`): `dsst__copy_data_new_tgt` (auto-creates the target), `dsst__copy_data_existing_tgt`, `dsst__copy_with_lookup_*`, `dlt__copy_data` (incremental-key filter parameters) and `INFA_Generic_Cloud_Service_Mapping`. A mapping task over one of them supplies its own connections, objects or `customQuery`, so no UI-authored mapping is needed. Each template shows `tasks=0` until used.

# Evidence

first genuine runs 2026-09-23; 46/46 SUCCESS per hourly cycle[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-174](../cdi/L-CDI-174.md)
