---
type: "IDMC Lesson"
title: "A lightweight DELETE in the target hid tens of millions of rows that IDMC had loaded: counts looked like missing data, and the rows were recoverable only until merges"
description: "During a lossless migration through IDMC, a cleanup DELETE (ClickHouse lightweight delete) masked rows that the capture lanes had already loaded, so per-table target counts fell far below what IDMC reported (for example…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-089"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A lightweight DELETE in the target hid tens of millions of rows that IDMC had loaded: counts looked like missing data, and the rows were recoverable only until merges

During a lossless migration through IDMC, a cleanup DELETE (ClickHouse lightweight delete) masked rows that the capture lanes had already loaded, so per-table target counts fell far below what IDMC reported (for example tens of millions of source rows loaded, 0 visible). The rows were still physically on disk and readable with `SETTINGS apply_deleted_mask = 0` until background merges purged them, which made recovery time-sensitive. Before reconciling an IDMC load against a target, read `system.mutations` and the DDL history for deletes on the target; compare IDMC's success rows with both visible and masked counts; and never run a delete on a migration target without a copy-out or an approved decision, because it also resets any progress cursor kept in the target.

# Evidence

Tens of millions of physical vs a few hundred thousand visible bronze rows (about 99 % masked across 147 source tables); run manifests 873 physical vs 61 visible (2026-11-01)[^evidence]

[^evidence]: Field evidence
