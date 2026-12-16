---
type: "IDMC Lesson"
title: "MDM / Customer 360 is not licensed on the org"
description: "Inferred from the login `products[]` list, which showed only Integration Cloud."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-066"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-011.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM / Customer 360 is not licensed on the org

Inferred from the login `products[]` list, which showed only Integration Cloud. Privileges, roles, the console apps and dozens of MDM design objects showed full entitlement. Was believed 2026-07-04 to 2026-07-06; overturned by [L-MDM-011](../mdm/L-MDM-011.md).

# Evidence

products[] read as entitlement (2026-07-04 to 2026-07-06)[^evidence]

[^evidence]: Field evidence
