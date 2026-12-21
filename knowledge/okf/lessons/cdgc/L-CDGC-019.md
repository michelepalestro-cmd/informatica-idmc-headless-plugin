---
type: "IDMC Lesson"
title: "The data360 catalog-source-management prefix is not reliably routed: create, update and purge on the ccgf plane"
description: "The same `data360/catalog-source-management/v1/catalogsources` prefix answered 200 in July 2026, returned an empty-body 404 identical to its bogus twin on idmc-api, the pod host and cdgc-api for one org on 2026-08-20 (w…"
tags: ["cdgc", "gotcha", "404"]
x-idmc-id: "L-CDGC-019"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The data360 catalog-source-management prefix is not reliably routed: create, update and purge on the ccgf plane

The same `data360/catalog-source-management/v1/catalogsources` prefix answered 200 in July 2026, returned an empty-body 404 identical to its bogus twin on idmc-api, the pod host and cdgc-api for one org on 2026-08-20 (while search with the same JWT returned 200), and answered 200 again on that org on 2026-09-28. Treat it as a secondary read path. Create, update and purge through `ccgf-catalog-source-management/api/v1/datasources`, and re-probe before building on the data360 form.

# Evidence

200 (July); empty 404 with identical bogus twin (2026-08-20); 200 (2026-09-28)[^evidence]

[^evidence]: Field evidence
