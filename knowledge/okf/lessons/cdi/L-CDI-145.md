---
type: "IDMC Lesson"
title: "Build the swap-ready package from the parity spec under the same mapping GUID"
description: "To point a parity-proven generated mapping at live tables, rebuild its package from the same spec: - set each target object to its live table; - rewrite parity-dataset references inside query sources to the live dataset…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-145"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build the swap-ready package from the parity spec under the same mapping GUID

To point a parity-proven generated mapping at live tables, rebuild its package from the same spec: - set each target object to its live table; - rewrite parity-dataset references inside query sources to the live datasets; - keep the mapping GUID; - assert that no parity reference is left. Import it with OVERWRITE and re-read the task. POSTing new targets to the task instead is a silent no-op ([L-CDI-050](../cdi/L-CDI-050.md)).

# Evidence

11 swap packages imported SUCCESSFUL; tasks then showed the live targets[^evidence]

[^evidence]: Field evidence
