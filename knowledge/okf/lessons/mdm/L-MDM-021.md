---
type: "IDMC Lesson"
title: "Read a master record by id: 200 in July, disputed later"
description: "`GET https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<runtimeId>/<id>` returned 200 with the record plus `_meta`, including `consolidation=MATCH_INDEXED` and `searchIndex=SEARCH_INDE…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-021"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read a master record by id: 200 in July, disputed later

`GET https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<runtimeId>/<id>` returned 200 with the record plus `_meta`, including `consolidation=MATCH_INDEXED` and `searchIndex=SEARCH_INDEXED`. A later review concluded that some early 200s were identity-service login HTML. Check the Content-Type and the body shape, not just the status. The consolidation and search-index tokens are not in the vendor docs, so pin their real values on a live read before gating on them.

# Evidence

200 with a live master record (2026-07-06/08); disputed in a 2026-07-26 review [disputed][^evidence]

[^evidence]: Field evidence
