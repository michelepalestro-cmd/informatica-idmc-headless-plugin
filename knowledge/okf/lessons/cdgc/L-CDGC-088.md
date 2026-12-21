---
type: "IDMC Lesson"
title: "Grey 'referenced' lineage nodes mean an unassigned connection"
description: "Upstream nodes shown as grey \"referenced\" stubs in the Lineage tab turn into real assets once their connection is assigned in MCC > Configure > Lineage > Assign Connections (for PostgreSQL the endpoint class is Database…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-088"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Grey 'referenced' lineage nodes mean an unassigned connection

Upstream nodes shown as grey "referenced" stubs in the Lineage tab turn into real assets once their connection is assigned in MCC > Configure > Lineage > Assign Connections (for PostgreSQL the endpoint class is Database).

# Evidence

UI playbook grounded in the vendor docs and a live org[^evidence]

[^evidence]: Field evidence
