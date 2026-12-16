---
type: "IDMC Lesson"
title: "An external REST runner that rewrites each mapping's SQL before every run makes the IDMC export alone unreproducible: keep the runner and its query templates with the assets"
description: "Run history showed that every address-verification run had been started over REST under a user login by a program outside IDMC."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-294"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An external REST runner that rewrites each mapping's SQL before every run makes the IDMC export alone unreproducible: keep the runner and its query templates with the assets

Run history showed that every address-verification run had been started over REST under a user login by a program outside IDMC. That program also rewrote each mapping task's source query (shard and slice predicates) before submitting it. The program was not on the workstation, and reading the VM's scheduler was blocked. So a v3 export plus the activity log showed what ran, but not how to run it again. If a runner owns parameters or SQL, version it with the IDMC assets, name it in the mapping description, and record its path and schedule in the runbook. Better still, move the per-run values into parameter files or in-out parameters that IDMC itself holds ([L-CDI-285](../cdi/L-CDI-285.md)). Refines [L-CDI-102](../cdi/L-CDI-102.md).

# Evidence

4 mapping tasks, every run submitted over REST by an external driver; driver location unknown at handoff time (2026-11-03)[^evidence]

[^evidence]: Field evidence
