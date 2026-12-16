---
type: "IDMC Lesson"
title: "One golden owner per entity scope: competing golden builds and run ids in the replace key give one entity several golden rows"
description: "Two pipelines both published golden rows for the same entities in one shared table, so part of one scope had two golden records per entity."
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-079"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One golden owner per entity scope: competing golden builds and run ids in the replace key give one entity several golden rows

Two pipelines both published golden rows for the same entities in one shared table, so part of one scope had two golden records per entity. Inside one publication, re-runs also accumulated (about twice as many rows as entity ids) because the replacing table's sort key carried the record id and publication id, so a replacing merge never collapsed them. Gate on two things: exactly one publication holding golden rows per scope, and count() = uniqExact(master_id) in the current publication. Make the master id the replace key of the golden table. Retire a superseded build with versioned tombstones, not deletes. Newer evidence: [L-MDM-083](../mdm/L-MDM-083.md). Newer evidence: [L-ENV-139](../environment-ops/L-ENV-139.md).

# Evidence

Shared table: two golden publications in one scope, about twice as many rows as ids in one of them; the separately built one-row-per-entity table passed (rows = ids) (2026-11-02)[^evidence]

[^evidence]: Field evidence
