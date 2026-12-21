---
type: "IDMC Lesson"
title: "Generate the orchestrator's new plan with a generator that proves coverage and order"
description: "Before switching an orchestrator to consolidated mappings, generate its plan from the old plan plus the swap spec."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-144"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generate the orchestrator's new plan with a generator that proves coverage and order

Before switching an orchestrator to consolidated mappings, generate its plan from the old plan plus the swap spec. Make the generator exit non-zero unless: - every replaced task's target is written by a new task; - every lane's new order is a valid topological order (reads after writers; raw views count as reads of their landing tables); - every replaced task in a lane has its successor in that lane. Run it with no network, inside the orchestrator's own image, and ship the plan as a separate file selected by an environment variable.

# Evidence

the generator ran sandboxed and emitted a plan, workflows and a report (staged)[^evidence]

[^evidence]: Field evidence
