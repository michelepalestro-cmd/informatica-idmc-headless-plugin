---
type: "IDMC Lesson"
title: "v2-created mapping tasks do not surface in a v3 type=='MTT' scan"
description: "A scan saw 0 MTTs while the tasks ran hourly."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-175"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-012.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2-created mapping tasks do not surface in a v3 type=='MTT' scan

A scan saw 0 MTTs while the tasks ran hourly. Later reads listed all of them; the earlier result was probably a filter or paging artifact. Was believed 2026-09-23; overturned by [L-CDI-012](../cdi/L-CDI-012.md).

# Evidence

Was believed 2026-09-23; overturned by L-CDI-012[^evidence]

[^evidence]: Field evidence
