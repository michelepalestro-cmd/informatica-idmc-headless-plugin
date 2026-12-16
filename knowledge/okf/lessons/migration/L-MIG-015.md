---
type: "IDMC Lesson"
title: "The hosted runtime name is reserved: remap objects bound to it inside the package"
description: "A runtime environment named 'Informatica Cloud Hosted Agent' cannot be created by import (`REPO_38210`)."
tags: ["migration", "gotcha", "REPO_38210"]
x-idmc-id: "L-MIG-015"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The hosted runtime name is reserved: remap objects bound to it inside the package

A runtime environment named 'Informatica Cloud Hosted Agent' cannot be created by import (`REPO_38210`). If the target is not entitled to the hosted runtime, remap every object bound to it to a self-hosted runtime environment inside the package (inner files, `exportMetadata.v2.json` entries and objectRefs, checksum lines) before importing.

# Evidence

15 objects remapped; import SUCCESSFUL (2026-09-28)[^evidence]

[^evidence]: Field evidence
