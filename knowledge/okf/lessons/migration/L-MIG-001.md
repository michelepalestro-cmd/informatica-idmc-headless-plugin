---
type: "IDMC Lesson"
title: "The v3 objects API is a read-only inventory; the migration import is the write path"
description: "`GET /public/core/v3/objects` (paged with `limit` and `skip`, optionally `q=type=='<TYPE>'`) lists design objects; `POST /public/core/v3/objects` returns 405 'Method not supported' and a per-object PATCH returns 404."
tags: ["migration", "law", "405"]
x-idmc-id: "L-MIG-001"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v3 objects API is a read-only inventory; the migration import is the write path

`GET /public/core/v3/objects` (paged with `limit` and `skip`, optionally `q=type=='<TYPE>'`) lists design objects; `POST /public/core/v3/objects` returns 405 'Method not supported' and a per-object PATCH returns 404. Create and change design objects through the v3 import (or a service's own create API where one exists, such as DBMI task/create), and use the objects list for inventory and read-back.

# Evidence

405 on POST and 404 on PATCH across orgs (2026-07-04 to 2026-07-25)[^evidence]

[^evidence]: Field evidence
