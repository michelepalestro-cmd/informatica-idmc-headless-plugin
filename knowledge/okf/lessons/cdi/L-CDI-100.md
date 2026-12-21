---
type: "IDMC Lesson"
title: "Normalize drifting source schemas once, in a schema-adaptive landing view"
description: "When two producers write the same table under different column names (e.g."
tags: ["cdi", "workaround"]
x-idmc-id: "L-CDI-100"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Normalize drifting source schemas once, in a schema-adaptive landing view

When two producers write the same table under different column names (e.g. during concurrent redeploys of two app versions), make the landing view schema-adaptive. Introspect the physical columns, and re-create the view adding `<physical> AS <canonical>` for each missing canonical name. Downstream mappings keep referencing canonical names.

# Evidence

21 tasks successful after the change; an old-schema test row aliased correctly, then removed[^evidence]

[^evidence]: Field evidence
