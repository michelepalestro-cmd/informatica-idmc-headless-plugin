---
type: "IDMC Lesson"
title: "Large cached lookups on a small Secure Agent fail with 'No space left on device': cut port precisions and filter the lookup query"
description: "A Secure Agent with only about 6.5 GB of free disk failed mappings with 'No space left on device' while it built lookup caches."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-281"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Large cached lookups on a small Secure Agent fail with 'No space left on device': cut port precisions and filter the lookup query

A Secure Agent with only about 6.5 GB of free disk failed mappings with 'No space left on device' while it built lookup caches. A cache is sized from the declared precision of the cached ports times the rows, not the actual data width, so wide string ports multiply the disk a lookup needs. Fix: declare small precisions on the lookup ports, and select only the columns and rows you need in the lookup query (`WHERE <key> IS NOT NULL` also guards against the NULL-key trap, [L-CDI-257](../cdi/L-CDI-257.md)). Keep the agent's cache directory on a filesystem with headroom ([L-AGENT-107](../agent/L-AGENT-107.md)).

# Evidence

lookup-heavy mappings failed with 'No space left on device' on an agent with about 6.5 GB free; with smaller precisions and filtered lookup queries they ran (2026-10-28)[^evidence]

[^evidence]: Field evidence
