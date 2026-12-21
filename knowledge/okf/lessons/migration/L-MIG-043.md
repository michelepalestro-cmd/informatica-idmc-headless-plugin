---
type: "IDMC Lesson"
title: "Make the source org read-only in the migration library"
description: "In the shared migration client, raise on any non-GET call to the source org unless an explicit override is set (export POSTs are allowed), log in once per org per session with no retry loop, take the base URL from `base…"
tags: ["migration", "security"]
x-idmc-id: "L-MIG-043"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make the source org read-only in the migration library

In the shared migration client, raise on any non-GET call to the source org unless an explicit override is set (export POSTs are allowed), log in once per org per session with no retry loop, take the base URL from `baseApiUrl`, and never print secrets. A migration then cannot write to the source by accident.

# Evidence

the source stayed unchanged through inventory and export (2026-09-28)[^evidence]

[^evidence]: Field evidence
