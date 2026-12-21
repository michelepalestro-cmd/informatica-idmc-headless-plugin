---
type: "IDMC Lesson"
title: "Inventory an org: page the objects list and snapshot the v2 details"
description: "Page `GET /public/core/v3/objects?limit=200&skip=<n>` until `skip` reaches `count`, filter client-side (tag, path prefix, a `[<tag>]` description marker), and snapshot the v2 lists (`/api/v2/connection`, `runtimeEnviron…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-035"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Inventory an org: page the objects list and snapshot the v2 details

Page `GET /public/core/v3/objects?limit=200&skip=<n>` until `skip` reaches `count`, filter client-side (tag, path prefix, a `[<tag>]` description marker), and snapshot the v2 lists (`/api/v2/connection`, `runtimeEnvironment`, `agent`, `schedule`, `mttask`, `workflow`, `mapping`) plus every mapping-task and workflow detail, because the lists hide `scheduleId` and `frsGuid`. Save the raw JSON for diffs and id maps.

# Evidence

full inventories of two orgs (2026-09-28)[^evidence]

[^evidence]: Field evidence
