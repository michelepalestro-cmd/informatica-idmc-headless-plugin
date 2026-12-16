---
type: "IDMC Lesson"
title: "Post-cutover host cleanup must never drop the live replication slot"
description: "When a new CDC task took over an old slot, that slot is the live one: host cleanup scripts must be check-only by default and refuse to drop a slot unless its consumer is known to be undeployed for good."
tags: ["org-cleanup", "law"]
x-idmc-id: "L-CLEAN-027"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Post-cutover host cleanup must never drop the live replication slot

When a new CDC task took over an old slot, that slot is the live one: host cleanup scripts must be check-only by default and refuse to drop a slot unless its consumer is known to be undeployed for good.

# Evidence

a staged host-cleanup script was rewritten to check-only (2026-09-29)[^evidence]

[^evidence]: Field evidence
