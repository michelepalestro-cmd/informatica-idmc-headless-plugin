---
type: "IDMC Lesson"
title: "The plan file is the contract with the orchestrator; keep one per org"
description: "The generator writes `{\"mode\",\"landing\":[{name,id,target,pg_table,chunked,chunk_capacity}],\"raw\":[...],\"raw_views\":[{target,sql}],\"medallion\":[{name,id,target,kind,reads}],\"views\":[{name,target,ddl}]}`."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-096"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The plan file is the contract with the orchestrator; keep one per org

The generator writes `{"mode","landing":[{name,id,target,pg_table,chunked,chunk_capacity}],"raw":[...],"raw_views":[{target,sql}],"medallion":[{name,id,target,kind,reads}],"views":[{name,target,ddl}]}`. Ids are v2 task ids. A partial build (`--only`) must not overwrite it. Keep one plan per org, and treat copies baked into images or copied to other hosts as generated from it.

# Evidence

three copies drifted; one held the previous org's ids after a migration[^evidence]

[^evidence]: Field evidence
