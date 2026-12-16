---
type: "IDMC Lesson"
title: "An unconnected lookup called with a NULL argument can return the value of a NULL-key row"
description: "`:LKP.<lookup>(<key>)` with `<key>` NULL returned the value stored on a row whose key column is NULL, so every record without a key got that one value."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-257"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An unconnected lookup called with a NULL argument can return the value of a NULL-key row

`:LKP.<lookup>(<key>)` with `<key>` NULL returned the value stored on a row whose key column is NULL, so every record without a key got that one value. Guard the call (`IIF(ISNULL(<key>), NULL, :LKP.<lookup>(<key>))`), add `WHERE <key> IS NOT NULL` to the lookup query, and give records that have no natural key a stable stand-in key (for example `'NOID-' || MD5(<email>)`) so they can still be looked up on the next run.

# Evidence

44 records with no source key all received one previous value from a cached query lookup (Use First Value) whose key column held NULLs; the next run gave 44 golden records the same identifier (2026-10-28)[^evidence]

[^evidence]: Field evidence
