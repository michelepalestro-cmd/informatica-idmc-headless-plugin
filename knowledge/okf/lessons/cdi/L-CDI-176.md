---
type: "IDMC Lesson"
title: "The v2 task resources exist on every pod"
description: "`/api/v2/dss`, `dtemplate`, `dmask`, `dreplicate`, `plan` and `fileListener` were assumed universal."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-176"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-015.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v2 task resources exist on every pod

`/api/v2/dss`, `dtemplate`, `dmask`, `dreplicate`, `plan` and `fileListener` were assumed universal. They mount per pod and per licensed engine. Was believed July 2026; overturned by [L-CDI-015](../cdi/L-CDI-015.md).

# Evidence

Was believed July 2026; overturned by L-CDI-015[^evidence]

[^evidence]: Field evidence
