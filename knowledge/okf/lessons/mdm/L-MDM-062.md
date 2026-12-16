---
type: "IDMC Lesson"
title: "A 403 on GET entity/<be>/<id> means the entity exists and you only lack rights"
description: "The identical 403 fires for a fabricated entity name, because the access check runs before the metadata lookup."
tags: ["mdm", "gotcha", "403"]
x-idmc-id: "L-MDM-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-009.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 403 on GET entity/<be>/<id> means the entity exists and you only lack rights

The identical 403 fires for a fabricated entity name, because the access check runs before the metadata lookup. Was believed to 2026-07-26; overturned by [L-MDM-009](../mdm/L-MDM-009.md).

# Evidence

403 read as existence (to 2026-07-26)[^evidence]

[^evidence]: Field evidence
