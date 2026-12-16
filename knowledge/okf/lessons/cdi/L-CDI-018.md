---
type: "IDMC Lesson"
title: "v2 object-id type codes and FRS document types"
description: "A v2 id is 20 characters: the 6-character v2 org id, a 2-character type code, then a 12-character sequence."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-018"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 object-id type codes and FRS document types

A v2 id is 20 characters: the 6-character v2 org id, a 2-character type code, then a 12-character sequence. Observed codes: `0Z` mapping task, `0N` workflow, `D0` schedule, `17` mapping, `0B` connection, `08` agent, `25` runtime environment. v3/FRS ids are 22-character base-62 GUIDs. FRS reports a mapping task as document type `MCT`, the same code an advanced taskflow's Data Task uses for "Task Type".

# Evidence

ids observed across two orgs; FRS move receipts[^evidence]

[^evidence]: Field evidence
