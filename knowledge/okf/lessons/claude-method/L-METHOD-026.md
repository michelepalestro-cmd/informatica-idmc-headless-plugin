---
type: "IDMC Lesson"
title: "Read what kind of 404 it is before concluding anything"
description: "`404` with a JSON or text body usually means a wrong path or host: keep hunting (the most common false negative)."
tags: ["claude-method", "law", "404"]
x-idmc-id: "L-METHOD-026"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read what kind of 404 it is before concluding anything

`404` with a JSON or text body usually means a wrong path or host: keep hunting (the most common false negative). `404` with an empty body, or `No static resource <path>`, means the route is absent. A typed product error inside a 404 (for example `DBMI_TASK_WAS_NOT_FOUND`) is a live handler answering a lookup. `403` and `405` point at a role gap or a read-only resource, never at entitlement. The MDM host returns `404 CMN00005` for bogus siblings too, so treat it as "no such route" unless a bogus twin differs.

# Evidence

Status decoder plus ingestion-host and MDM-host probes[^evidence]

[^evidence]: Field evidence
