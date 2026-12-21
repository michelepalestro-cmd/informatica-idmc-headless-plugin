---
type: "IDMC Lesson"
title: "Anything a migration import creates needs a UI click to deploy or publish"
description: "The July verdict table said import creates an object but deploying or publishing it is always a UI click."
tags: ["migration", "wall"]
x-idmc-id: "L-MIG-067"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-024.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anything a migration import creates needs a UI click to deploy or publish

The July verdict table said import creates an object but deploying or publishing it is always a UI click. CAI publish (`asset/v1/publish`) and DBMI deploy (`task/deploy` on `<pod>-ing`) are headless follow-ups; MDM model deploy is still UI in these sources. Was believed 2026-07-26 to 2026-09-22; overturned by [L-MIG-024](../migration/L-MIG-024.md).

# Evidence

58-headless-verdicts table (2026-07-26)[^evidence]

[^evidence]: Field evidence
