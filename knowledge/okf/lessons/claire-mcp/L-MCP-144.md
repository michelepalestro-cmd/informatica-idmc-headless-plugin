---
type: "IDMC Lesson"
title: "Scope follow-up searches to a source with filterSpec.origin"
description: "Once a result reveals an asset's origin (catalog source id), pass filterSpec={origin:['<originId>']} on later searches."
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-144"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scope follow-up searches to a source with filterSpec.origin

Once a result reveals an asset's origin (catalog source id), pass filterSpec={origin:['<originId>']} on later searches. query='*' with an origin filter lists co-located siblings (the connected domain from the same source); a KEYWORD name plus an origin filter resolves a known asset precisely and drops same-name staging duplicates from other sources. When a search returns only columns, read the column's location/path for the parent table and origin instead of re-searching broadly.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
