---
type: "IDMC Lesson"
title: "Resolve ids across planes: frsGuid, name match for workflows, assetFrsGuid, v3 lookup by path"
description: "A v2 task's v3 id is its `frsGuid` (from the detail GET)."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-009"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Resolve ids across planes: frsGuid, name match for workflows, assetFrsGuid, v3 lookup by path

A v2 task's v3 id is its `frsGuid` (from the detail GET). v2 workflows carry no `frsGuid`: list v3 `type=='WORKFLOW'` objects and match the last path segment to the name, requiring exactly one hit. A v2 mapping's v3 id is its `assetFrsGuid`. `POST /public/core/v3/lookup {"objects":[{"path":"<project>/<folder>/<name>","type":"MTT"}]}` resolves by path. Cache name → GUID per org.

# Evidence

workflow placement and a taskflow generator depended on it; deletes resolved this way on 2026-09-28[^evidence]

[^evidence]: Field evidence
