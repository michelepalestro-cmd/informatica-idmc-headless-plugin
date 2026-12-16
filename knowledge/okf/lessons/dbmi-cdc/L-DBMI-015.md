---
type: "IDMC Lesson"
title: "One DBMI job per replication slot; never run two CDC jobs into the same target"
description: "Only one job may consume a logical slot, and an old-org and a new-org job writing the same warehouse tables would double-write."
tags: ["dbmi-cdc", "law"]
x-idmc-id: "L-DBMI-015"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One DBMI job per replication slot; never run two CDC jobs into the same target

Only one job may consume a logical slot, and an old-org and a new-org job writing the same warehouse tables would double-write. Create or import the new task early and deploy it, but do not start it; at the switch, stop the old job first, then start the new one.

# Evidence

one consumer, 0 errors, confirmed_flush lag 0 after the switch (2026-09-28)[^evidence]

[^evidence]: Field evidence
