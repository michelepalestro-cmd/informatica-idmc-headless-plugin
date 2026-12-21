---
type: "IDMC Lesson"
title: "Make glossary scripts idempotent and reversible"
description: "Search before create: ES `term` on `core.classType` (Domain or BusinessTerm), match `core.name`, and for a term require the domain identity inside `core.location`."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-052"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make glossary scripts idempotent and reversible

Search before create: ES `term` on `core.classType` (Domain or BusinessTerm), match `core.name`, and for a term require the domain identity inside `core.location`. Keep a registry file (key > identity, externalId, source id) written after each create; on re-run reuse what exists; an `--undo` mode deletes registry items in reverse order. Write an undo JSON of every description you replace before the PATCH. Rebuild a glossary in another org from a read-only export of the source org, because glossary content does not travel in the v3 package ([L-CDGC-071](../cdgc/L-CDGC-071.md)).

# Evidence

Re-runs created nothing twice; undo files used for the renames[^evidence]

[^evidence]: Field evidence
