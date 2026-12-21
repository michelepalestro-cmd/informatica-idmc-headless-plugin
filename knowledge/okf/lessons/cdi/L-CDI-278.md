---
type: "IDMC Lesson"
title: "Merge two mappings into one by transplanting transformations between exports: re-point every $$class by class name and give fresh $$IDs"
description: "Every IMF document numbers its classes in its own `metadata.$$classInfo`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-278"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Merge two mappings into one by transplanting transformations between exports: re-point every $$class by class name and give fresh $$IDs

Every IMF document numbers its classes in its own `metadata.$$classInfo`. So a transformation copied from another mapping's export keeps `$$class` numbers that mean something else in the target document. To transplant: deep-copy the node, map each `$$class` number to its class name in the source document, then to that name's number in the target document, adding a new entry (max index + 1) when the target lacks the class. Then give every object a fresh `$$ID` and update the `##ID` references to match. Rename field references to the new upstream's port names (for example the parser's ports instead of the middle table's columns). Drop the intermediate target and its TmplLink, and link the last kept transformation to the first transplanted one. Then refresh the DTEMPLATE zip: the bin entry's size in `fileRecord.json`, `mappingTemplate.json` (description, and references[] for every model and connection still used, [L-MIG-076](../migration/L-MIG-076.md)) and the SHA-256 lines in `exportPackage.chksum`. Import with OVERWRITE under the id of the mapping you keep, so its task and the taskflow step run the merged mapping unchanged. Proven by merging a parse-to-table mapping and a rules mapping (3 rule specifications and a status expression) into one parse, rules and target mapping.

# Evidence

Two merged mappings imported, validated and ran SUCCESS: 29 rows each run, 95-167 s, with the task and taskflow ids unchanged (2026-10-26)[^evidence]

[^evidence]: Field evidence
