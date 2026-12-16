---
type: "IDMC Lesson"
title: "Anatomy of a catalog-source definition"
description: "A GET returns: `type` (e.g."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-021"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anatomy of a catalog-source definition

A GET returns: `type` (e.g. `PostgreSQL`, `Google BigQuery`, `IICS`, `Salesforce`, `Microsoft Fabric Data Warehouse`); `typeOptions.configurationProperties[]` option groups of `{key, values[], additionalMetadata}` (a database or SaaS source carries `ConnectionId` = the v2 connection id; an IICS source carries `IICS URL`, `IICS User`, `IICS Password`); `capabilities[]` of `{capabilityName, configurationProperties[]}` (Metadata Extraction has group "Metadata Extraction OptionGroup" with `Metadata Change Option` Retain|Delete and `Type of scan` Full; Data Profiling can carry group "Data Profiling Scope"); `typeCapabilities[]` holding per-capability filters ("Metadata Filter Config", "Profiling Filter Config", "Lineage Discovery Filter Config"); `globalConfigOptions[]` with `Execution` (group "Runtime Settings" > `Runtime Environment` = `<reId>`; group "Metadata Sync Settings" > `Mode of Execution` = `Full Sync`) and `Configuration` (group "Metadata and Data Filters" > `Filter Options` = `Filter Conditions`); plus `custom`, `endOfLife`, `overrides[]`, `customAttributes`.

# Evidence

GET bodies of five sources of four types (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
