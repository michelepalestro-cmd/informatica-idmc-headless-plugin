---
type: "IDMC Lesson"
title: "A 403 on GET entity/<be>/<id> fires before the metadata lookup and proves nothing; data360 businessEntities is a fake 200"
description: "`GET .../business-entity/public/api/v1/entity/<be>/<id>` returns 403 identically for a nonsense entity name, because the access check runs before the metadata lookup, so a 403 proves only that the plane is real."
tags: ["mdm", "overturned", "403"]
x-idmc-id: "L-MDM-009"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-27"}]
stale_after: "2026-11-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 403 on GET entity/<be>/<id> fires before the metadata lookup and proves nothing; data360 businessEntities is a fake 200

`GET .../business-entity/public/api/v1/entity/<be>/<id>` returns 403 identically for a nonsense entity name, because the access check runs before the metadata lookup, so a 403 proves only that the plane is real. On the `idmc-api` host, `/data360/mdm/v1/businessEntities` returned a byte-identical 200 for its bogus twin: prefix routing, not a handler. Never cite either as evidence. Supersedes [L-MDM-062](../mdm/L-MDM-062.md).

# Evidence

bogus twins on the entity name and on the path (2026-07-26/27)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-062](../mdm/L-MDM-062.md)
