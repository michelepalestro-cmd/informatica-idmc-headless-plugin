---
type: "IDMC Lesson"
title: "Read the kind of 404 before concluding anything; a 405 proves the route exists"
description: "A 404 with a text or JSON body means a wrong path, host or domain label: keep hunting."
tags: ["auth", "law", "404", "405"]
x-idmc-id: "L-AUTH-012"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read the kind of 404 before concluding anything; a 405 proves the route exists

A 404 with a text or JSON body means a wrong path, host or domain label: keep hunting. A Spring `No static resource` body means the service is deployed but has no handler at that path; an empty-body 404 after a host sweep means nothing serves the prefix; a typed product error such as `DBMI_TASK_WAS_NOT_FOUND` means a live handler missed a lookup. A 405 means the route exists without that verb, and even known-good collections 404 at their parent path (`.../v1/catalogsources` 200, `.../v1` 404). Confirm with a known-good sibling, the right host and a bogus twin before calling anything a wall.

# Evidence

405 vs 404 contrast on data360 routes (2026-07-06); parent-path 404 beside a 200 collection (2026-07-04); typed error on the -ing host vs bare 404 on the pod host (2026-07-26)[^evidence]

[^evidence]: Field evidence
