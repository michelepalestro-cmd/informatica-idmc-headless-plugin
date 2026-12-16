---
type: "IDMC Lesson"
title: "Cloning needs a same-type object: an empty org has nothing to export"
description: "On an empty org the export fails with `MigrationSvc_041` because there is no template."
tags: ["migration", "wall"]
x-idmc-id: "L-MIG-026"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cloning needs a same-type object: an empty org has nothing to export

On an empty org the export fails with `MigrationSvc_041` because there is no template. Check with an unfiltered `GET /public/core/v3/objects?limit=5`: `count:1` with only a default project is decisive, while a type-filtered count 0 proves nothing. For a type with no object in the org, author one seed (UI), or build the package from scratch where its format is known (mappings, CAI assets, taskflows).

# Evidence

empty org (2026-07-26); from-scratch packages proven (2026-09-25 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
