---
type: "IDMC Lesson"
title: "Clone-authored design objects do not persist in a shared org"
description: "A read-only v3 scan found none of the objects authored by migration clones the day before and concluded they had been removed."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
status: "deprecated"
superseded_by: "/lessons/claude-method/L-METHOD-038.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone-authored design objects do not persist in a shared org

A read-only v3 scan found none of the objects authored by migration clones the day before and concluded they had been removed. The scan used the wrong type name (`DBMI` instead of `DBMI_TASK`, which returns 0 rather than an error) and missed objects sitting in another user's project. Was believed 2026-09-23 to 2026-09-25; overturned by [L-METHOD-038](../claude-method/L-METHOD-038.md).

# Evidence

One org-wide scan by type name[^evidence]

[^evidence]: Field evidence
