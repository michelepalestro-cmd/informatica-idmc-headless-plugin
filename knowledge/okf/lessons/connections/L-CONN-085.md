---
type: "IDMC Lesson"
title: "IDMC native writes into Fabric land nothing"
description: "A Fabric-target task reported SUCCESS with 0 rows in a drop test, attributed to an unset OneLake staging setting, so rows were landed by a direct loader instead."
tags: ["connections", "wall"]
x-idmc-id: "L-CONN-085"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-071.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDMC native writes into Fabric land nothing

A Fabric-target task reported SUCCESS with 0 rows in a drop test, attributed to an unset OneLake staging setting, so rows were landed by a direct loader instead. A later task with a create-new-at-runtime target landed rows through the IDMC engine. Was believed early July 2026; overturned by [L-CONN-071](../connections/L-CONN-071.md).

# Evidence

0 -> 10 rows by the IDMC task alone (2026-07-09)[^evidence]

[^evidence]: Field evidence
