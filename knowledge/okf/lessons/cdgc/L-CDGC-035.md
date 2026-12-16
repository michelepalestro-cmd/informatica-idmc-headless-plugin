---
type: "IDMC Lesson"
title: "Capability names are the UI display names, e.g. Metadata Extraction"
description: "Use display names in `capabilityNames` and in definitions: \"Metadata Extraction\", \"Data Profiling\", \"Data Classification\", \"Lineage Discovery\", \"Data Quality\", \"Data Observability\"."
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-035"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Capability names are the UI display names, e.g. Metadata Extraction

Use display names in `capabilityNames` and in definitions: "Metadata Extraction", "Data Profiling", "Data Classification", "Lineage Discovery", "Data Quality", "Data Observability". The UI also lists Relationship Discovery and Glossary Associations (exact API names not captured). Enum-style names such as `CATALOG_EXTRACT` from a July 2026 reference example are not what the proven runs used. Job task hierarchies also show internal steps such as "Auto Classification" and "Bulk Ingestion".

# Evidence

Runs accepted with display names (2026-08-20, 2026-09-24..29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-134](../cdgc/L-CDGC-134.md)
