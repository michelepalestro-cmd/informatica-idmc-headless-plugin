---
type: "IDMC Lesson"
title: "Run a scan: POST data360/executable/v1/catalogsource/<id> with a non-empty capabilityNames"
description: "`POST https://idmc-api.<domain>.informaticacloud.com/data360/executable/v1/catalogsource/<catalogSourceId>` with the three identity headers and `{\"capabilityNames\":[\"Metadata Extraction\",\"Data Profiling\",\"Data Classific…"
tags: ["cdgc", "overturned", "400", "406", "500"]
x-idmc-id: "L-CDGC-034"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run a scan: POST data360/executable/v1/catalogsource/<id> with a non-empty capabilityNames

`POST https://idmc-api.<domain>.informaticacloud.com/data360/executable/v1/catalogsource/<catalogSourceId>` with the three identity headers and `{"capabilityNames":["Metadata Extraction","Data Profiling","Data Classification","Lineage Discovery"]}` (only capabilities configured on the source) returns 201 (200 also seen) with `jobId` and `trackingURI`. Errors: empty list = 500 "no capability is being chosen"; wrong body shape = 400 "Failed to read request"; missing header = 500 ccgf-auth-pep "Login sessionID is missing" (or 406); 406 "Job is in progress" = a run of that source is already active; GET or DELETE = 405. The same body worked on `/data360/catalog-source-management/v1/catalogsources/<id>/sync` and on the `cdgc-api` host. Every scan is IPU-metered.

# Evidence

201 + jobId in June, July and September 2026 on three orgs[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-120](../cdgc/L-CDGC-120.md)
