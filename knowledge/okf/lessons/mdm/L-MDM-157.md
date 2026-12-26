---
type: "IDMC Lesson"
title: "Removing a source's value over REST makes the master value blank for good"
description: "PATCH op remove, or PUT without the field, counts as 'this source says blank' and the blank survives by source rank, even after a lower source sends its value again."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-157"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Removing a source's value over REST makes the master value blank for good

PATCH op remove, or PUT without the field, counts as 'this source says blank' and the blank survives by source rank, even after a lower source sends its value again. To retire an outdated value, replace it with the winning one and keep the old one in a history field group.

# Evidence

7 variants tried, only replace worked (2026-12-25)[^evidence]

[^evidence]: Field evidence
