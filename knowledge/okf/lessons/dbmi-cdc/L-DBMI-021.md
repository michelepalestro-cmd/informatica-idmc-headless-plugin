---
type: "IDMC Lesson"
title: "An imported DBMI task keeps the source's slot and publication names, and its first start re-runs the initial load"
description: "A DBMI task imported from another org carries the source's replication slot and publication; change them, or reuse them deliberately, before deploying."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-021"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An imported DBMI task keeps the source's slot and publication names, and its first start re-runs the initial load

A DBMI task imported from another org carries the source's replication slot and publication; change them, or reuse them deliberately, before deploying. On its first start a CDC_COMBINED task with cdcStartPoint LATEST re-runs the initial load, rewriting the target tables before it streams.

# Evidence

import read-back and the 3-minute re-baseline (2026-09-28)[^evidence]

[^evidence]: Field evidence
