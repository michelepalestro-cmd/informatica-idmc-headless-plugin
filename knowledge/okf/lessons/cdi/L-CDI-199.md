---
type: "IDMC Lesson"
title: "Key-sync deletes in a consolidated mapping can erase history the old tasks kept"
description: "A generated 'full key sync' pattern (source keys outer-joined to target keys, missing keys deleted) is right for mirrors, but wrong for append-history targets such as posted invoices."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-199"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Key-sync deletes in a consolidated mapping can erase history the old tasks kept

A generated 'full key sync' pattern (source keys outer-joined to target keys, missing keys deleted) is right for mirrors, but wrong for append-history targets such as posted invoices. A mapping that posts one file at a time would have deleted every row from earlier files. For history targets use insert + update only. Prove it on a scratch copy seeded with the live rows: the count must stay the same and the diff must be 0.

# Evidence

Caught before go-live: 180 earlier invoices would have been deleted; insert+update kept all 360 (2026-09-30)[^evidence]

[^evidence]: Field evidence
