---
type: "IDMC Lesson"
title: "Import OIE_007 'Internal application provider error' on a pruned mapping: its template still references models the package no longer lists"
description: "A mapping cloned from a multi-lane export and pruned to one lane imported as `OIE_007 ..."
tags: ["migration", "gotcha", "500", "OIE_007"]
x-idmc-id: "L-MIG-076"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Import OIE_007 'Internal application provider error' on a pruned mapping: its template still references models the package no longer lists

A mapping cloned from a multi-lane export and pruned to one lane imported as `OIE_007 ... Failed to import object [...] of type [DTEMPLATE] ... Internal application provider error`, with nothing more in the job log and a 500 on the job's `?expand=objects`. The IMF itself was consistent (every `##ID` resolved). The cause was `mappingTemplate.json` inside the DTEMPLATE zip: its `references[]` still listed the structure models (`refType: structureDefinition`) of the removed lanes, while the package's `exportMetadata.v2.json` listed only the kept model and the connection in the mapping's `objectRefs`. Making the two agree (drop the removed references, or keep both lists complete) imported SUCCESSFUL on the next try. When pruning, rebuild `references[]` from the transformations you keep, and list each referenced model and connection in `exportedObjects` by id with its CURRENT path and name. Newer evidence: [L-MIG-100](../migration/L-MIG-100.md).

# Evidence

Same package FAILED with the stale references and SUCCESSFUL after removing them; the clone then validated and ran[^evidence]

[^evidence]: Field evidence
