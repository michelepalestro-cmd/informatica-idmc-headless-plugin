---
type: "IDMC Lesson"
title: "After every golden-table rebuild, compare its row count and identity-status mix with the previous build before you declare it done: one rebuild silently doubled the table with held provisional records"
description: "An overnight rebuild of a one-row-per-entity golden table wrote about twice the rows of the previous build."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-083"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-04"}]
stale_after: "2027-03-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After every golden-table rebuild, compare its row count and identity-status mix with the previous build before you declare it done: one rebuild silently doubled the table with held provisional records

An overnight rebuild of a one-row-per-entity golden table wrote about twice the rows of the previous build. About half of them were provisional identities (provisional address, provisional business key or source-id-only). The serving gate held: none of the provisional rows were serving or ML eligible. But every mastering rule fell to about half (class mastered, identity confirmed, address verified), so the table-level score dropped and looked like a data regression. Add a post-build check: total rows, distinct entity ids and rows by resolution status against the last build, with a tolerance. Score eligible rows and all rows separately. Then decide whether held records belong in the golden table at all. Refines [L-MDM-079](../mdm/L-MDM-079.md).

# Evidence

Golden table about twice the previous build, written over about 20 h; about half provisional (address, business-key and source-id-only); most confirmed rows serving (2026-11-04)[^evidence]

[^evidence]: Field evidence
