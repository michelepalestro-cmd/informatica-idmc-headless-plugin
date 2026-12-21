---
type: "IDMC Lesson"
title: "A REST delete of a CDGC catalog source only purges it; the definition stays"
description: "`DELETE https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` purges the harvested metadata (a bulk purge job) and leaves the definition listed; delete the definition in…"
tags: ["org-cleanup", "wall", "400"]
x-idmc-id: "L-CLEAN-015"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A REST delete of a CDGC catalog source only purges it; the definition stays

`DELETE https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` purges the harvested metadata (a bulk purge job) and leaves the definition listed; delete the definition in Metadata Command Center, and back up the source JSON first. A delete while a scan is stuck returns 400 'Job is in progress ... cancel current job', with no cancel API, and de-registration can lag many minutes. Supersedes [L-CLEAN-032](../org-cleanup/L-CLEAN-032.md).

# Evidence

purges confirmed with the definitions still listed (2026-09-29); 400 on a stuck scan (2026-06-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CLEAN-032](../org-cleanup/L-CLEAN-032.md)
