---
type: "IDMC Lesson"
title: "A CAI process cannot be scheduled natively, so scheduling needs a DI taskflow or browser automation"
description: "The process Start binding offers only REST/SOAP and Event, so native scheduling looked impossible."
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-104"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-045.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CAI process cannot be scheduled natively, so scheduling needs a DI taskflow or browser automation

The process Start binding offers only REST/SOAP and Event, so native scheduling looked impossible. Scheduling is a separate layer: the restadmin scheduler schedules REST-bound processes. Was believed 2026-07-09; overturned by [L-CAI-045](../cai/L-CAI-045.md).

# Evidence

Start binding options inspected (2026-07-09)[^evidence]

[^evidence]: Field evidence
