---
type: "IDMC Lesson"
title: "List catalog-source types with GET datasourceTypes"
description: "`GET .../ccgf-catalog-source-management/api/v1/datasourceTypes` lists the types the org can create (for example PostgreSQL, Google BigQuery, IICS)."
tags: ["cdgc", "overturned", "404"]
x-idmc-id: "L-CDGC-016"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List catalog-source types with GET datasourceTypes

`GET .../ccgf-catalog-source-management/api/v1/datasourceTypes` lists the types the org can create (for example PostgreSQL, Google BigQuery, IICS). Confirm the type exists before cloning a definition. The older `GET /data360/catalog-source-management/v1/catalogsourcetypes` still returns 404; in July 2026 that 404 was read as "types can only be picked in the MCC wizard". Each listed type carries `iicsConnectionTypes`, `optionGroups` and `documentationInfo` (for PostgreSQL: `sourceSystemVersions` '10.x through 14.x', authentication modes Database and Kerberos, Data Quality exception management 'Yes'; page with `?offset=0&limit=200`). `GET .../api/v1/type/<TypeName>/capability/<CapabilityName, URL-encoded>/configuration` (for example `type/PostgreSQL/capability/Data%20Quality/configuration`) returns that capability's option groups, each option with its `name`, `dataType`, `required`, `defaultValue`, `staticValues` and `conditions` (the typeCapabilities layer, [L-CDGC-143](../cdgc/L-CDGC-143.md)): for Data Quality the `Data Quality Scope` group offers `Sampling Type` (All Rows, Limit N Rows as the default, or Custom Query), `No of rows to limit` (default 1000), `Sampling Query` and `Runtime Environment`; Data Classification returned no option groups at the type level, so there is no classification auto-accept threshold to set there ([L-CDGC-061](../cdgc/L-CDGC-061.md)). Build catalog-source bodies from these reads rather than guessing option keys.

# Evidence

Types listed before the creates of 2026-09-24; both routes 200 with the catalog identity headers, and the PostgreSQL type with its Data Quality and Data Classification configurations read (2026-10-03)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-124](../cdgc/L-CDGC-124.md)
