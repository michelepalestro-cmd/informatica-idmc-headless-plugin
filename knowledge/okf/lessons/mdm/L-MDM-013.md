---
type: "IDMC Lesson"
title: "Clone MDM design objects through the migration package (design layer only)"
description: "BUSINESS_ENTITY, MDM_SRC_SYSTEM, REFERENCE_ENTITY and RULE_SPECIFICATION objects travel in v3 migration packages: export a same-type template, retarget namespace, GUID, name and FRS id, recompute the checksums, upload w…"
tags: ["mdm", "recipe", "400"]
x-idmc-id: "L-MDM-013"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone MDM design objects through the migration package (design layer only)

BUSINESS_ENTITY, MDM_SRC_SYSTEM, REFERENCE_ENTITY and RULE_SPECIFICATION objects travel in v3 migration packages: export a same-type template, retarget namespace, GUID, name and FRS id, recompute the checksums, upload with `POST /public/core/v3/import/package` (multipart), start it, and poll to SUCCESSFUL. It is free. The import lands design objects; whether they are runtime-effective without a Modeler step is part of the dispute in [L-MDM-007](../mdm/L-MDM-007.md), so verify with the ingest gate. An org with no same-type object has no template (export answers `400 MigrationSvc_041`), and importing an entity exported from another org into an empty MDM org is untested.

# Evidence

imports SUCCESSFUL for a 41-field and a 15-field entity, a source system, reference entities and a rule spec (2026-07-04/05)[^evidence]

[^evidence]: Field evidence
