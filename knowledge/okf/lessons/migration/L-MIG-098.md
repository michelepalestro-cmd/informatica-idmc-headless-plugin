---
type: "IDMC Lesson"
title: "Decide the source-control scope before you switch it on: there is no unlink endpoint, and the way back is manual"
description: "Before source control can be disabled on a read/write org every asset must be unlinked, and projects and folders unlink only after every object in them is unlinked."
tags: ["migration", "law"]
x-idmc-id: "L-MIG-098"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Decide the source-control scope before you switch it on: there is no unlink endpoint, and the way back is manual

Before source control can be disabled on a read/write org every asset must be unlinked, and projects and folders unlink only after every object in them is unlinked. The repository URL cannot be changed while any asset is source-controlled, and the org cannot move from read/write to read-only while anything is checked out. UNLINK exists only as an action type in status responses, not as an endpoint, so backing out of source control on a large org is click work in the UI. Pilot on a scratch org or a single project (Enable Project Level Source Control), use one development org per repository with read-only test and production orgs, and check in a planned scope rather than everything.

# Evidence

Vendor disabling and unlinking pages (Aug 2026) read 2026-10-02; no unlink route in the v3 reference[^evidence]

[^evidence]: Field evidence
