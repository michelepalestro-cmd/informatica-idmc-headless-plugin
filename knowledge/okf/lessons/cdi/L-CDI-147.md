---
type: "IDMC Lesson"
title: "A task in no taskflow may be obsolete, not a bug: check whether its target became a view"
description: "An audit flagged a raw task in no taskflow as leaving a mart on a stale snapshot."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-147"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A task in no taskflow may be obsolete, not a bug: check whether its target became a view

An audit flagged a raw task in no taskflow as leaving a mart on a stale snapshot. Its raw object had become a live view over the landing table when that table's long text moved to the JSON path, so the mart read live data and the task was simply obsolete. Delete it; do not add it back to a taskflow, because it would overwrite the view with a table.

# Evidence

the audit's stale-data bug retracted the same day; a coverage map marked the task for deletion[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-188](../cdi/L-CDI-188.md)
