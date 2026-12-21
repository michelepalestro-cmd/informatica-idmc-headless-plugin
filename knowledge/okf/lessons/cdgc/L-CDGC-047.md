---
type: "IDMC Lesson"
title: "REST DELETE purges a catalog source's metadata; the definition needs an MCC UI delete"
description: "`DELETE https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` starts a bulk purge job that removes the harvested metadata, but the catalog-source definition stays listed:…"
tags: ["cdgc", "wall", "400", "404"]
x-idmc-id: "L-CDGC-047"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST DELETE purges a catalog source's metadata; the definition needs an MCC UI delete

`DELETE https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` starts a bulk purge job that removes the harvested metadata, but the catalog-source definition stays listed: delete it in MCC > Catalog Sources and keep an id list for that UI step. Back up the source JSON (GET) and harvest its GUID-keyed links first ([L-CDGC-084](../cdgc/L-CDGC-084.md)). History: in June 2026 a DELETE on the data360 prefix returned 400 "Job is in progress" (route live, lock held); in August 2026 it returned an empty 404 on one org.

# Evidence

Purge jobs COMPLETED; the definitions were still listed afterwards[^evidence]

[^evidence]: Field evidence
