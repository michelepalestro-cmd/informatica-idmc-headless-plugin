---
type: "IDMC Lesson"
title: "Classify a dataset before matching it: rows repeated per scope in a registry are the grain, not duplicates"
description: "A source registry that keeps one row per dataset per region repeats every dataset that covers all regions once per region, so a same-name or same-domain duplicate check reports most of the table as duplicates."
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-077"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Classify a dataset before matching it: rows repeated per scope in a registry are the grain, not duplicates

A source registry that keeps one row per dataset per region repeats every dataset that covers all regions once per region, so a same-name or same-domain duplicate check reports most of the table as duplicates. Decide the archetype first (entity master, registry, versioned asset, definition, event) and the grain (one row = dataset x scope). Model registries as provider -> dataset -> per-scope feed, and count only same name + same scope as a duplicate. Placeholder foreign keys such as 'unresolved' on the referencing table are orphans and belong in the registry's acceptance gate.

# Evidence

A registry of under two thousand rows: most rows sat in same-domain or same-name groups, but only 6 same-name-and-scope groups (12 rows) were real duplicates; hundreds of thousands of referencing rows carried the placeholder id (2026-11-02)[^evidence]

[^evidence]: Field evidence
