---
type: "IDMC Lesson"
title: "The CDGC search API needs an undiscovered query parameter; verify assets in the Explore UI instead"
description: "The documented search path kept returning 400, which led to UI-only verification."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-122"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-28"}]
stale_after: "2026-10-26"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-073.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CDGC search API needs an undiscovered query parameter; verify assets in the Explore UI instead

The documented search path kept returning 400, which led to UI-only verification. The Elasticsearch endpoint with X-INFA-SEARCH-LANGUAGE works. Was believed until 2026-06-28; overturned by [L-CDGC-073](../cdgc/L-CDGC-073.md) (Search the catalog: POST data360/search/api/v1/search with an Elasticsearch body).

# Evidence

Was believed until 2026-06-28; overturned 2026-06-28 by L-CDGC-073[^evidence]

[^evidence]: Field evidence
