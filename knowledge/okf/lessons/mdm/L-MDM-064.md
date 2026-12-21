---
type: "IDMC Lesson"
title: "The <pod>-mdm host is not mounted on this org"
description: "Declared after `/business-360/*` returned 404."
tags: ["mdm", "gotcha", "403"]
x-idmc-id: "L-MDM-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-010.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The <pod>-mdm host is not mounted on this org

Declared after `/business-360/*` returned 404. Another prefix on the same host answered with a role-gap 403 while its bogus sibling returned 404. Was believed 2026-07-26; overturned by [L-MDM-010](../mdm/L-MDM-010.md).

# Evidence

404 on one prefix (2026-07-26)[^evidence]

[^evidence]: Field evidence
