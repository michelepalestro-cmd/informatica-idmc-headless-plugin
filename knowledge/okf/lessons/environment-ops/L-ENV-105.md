---
type: "IDMC Lesson"
title: "No backup at all: a ClickHouse FREEZE gives an immediate, near-free guard against a bad write while offsite backup waits for spend approval"
description: "A warehouse of over a billion rows on one host had no backup of any kind (RPO unbounded) while repairs and loads were running."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-105"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-02"}]
stale_after: "2026-11-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No backup at all: a ClickHouse FREEZE gives an immediate, near-free guard against a bad write while offsite backup waits for spend approval

A warehouse of over a billion rows on one host had no backup of any kind (RPO unbounded) while repairs and loads were running. `ALTER TABLE <db>.<table> FREEZE WITH NAME '<tag>'` on each critical table creates hardlinked immutable parts under the server's `shadow/<tag>/` directory at about zero extra space; it protects against an accidental DROP, a bad backfill or a logical corruption, but not against losing the disk or the host. Use it as the zero-cost first step, then get the offsite backup approved (spend rule) and drill a restore. Remove the frozen parts when the offsite copy is verified, or they pin disk as merges replace parts.

# Evidence

14 tables frozen with no measurable disk growth; offsite DR still pending approval at the time (2026-08-02)[^evidence]

[^evidence]: Field evidence
