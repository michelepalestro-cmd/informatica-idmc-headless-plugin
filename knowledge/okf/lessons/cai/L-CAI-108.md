---
type: "IDMC Lesson"
title: "CAI is not provisioned or not licensed on the org"
description: "Read from the login `products[]` list, from probes taken before any assets existed, and later from an agent that seemed to lack a Process Server runtime."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-108"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-21"}]
stale_after: "2027-01-19"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-077.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI is not provisioned or not licensed on the org

Read from the login `products[]` list, from probes taken before any assets existed, and later from an agent that seemed to lack a Process Server runtime. Engine lists, PROCESS objects and the deployed-service list proved CAI entitled and running. Was believed 2026-07-04 to 2026-07-05; again 2026-09-21; overturned by [L-CAI-077](../cai/L-CAI-077.md).

# Evidence

products[] misread and early probes (2026-07-04, 2026-07-05, 2026-09-21)[^evidence]

[^evidence]: Field evidence
