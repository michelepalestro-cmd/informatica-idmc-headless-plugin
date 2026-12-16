---
type: "IDMC Lesson"
title: "The v3 type filter is not validated: a wrong type name returns 0, not an error"
description: "`GET /public/core/v3/objects?q=type=='<X>'` returns the same clean `{\"count\":0,\"objects\":[]}` for a fabricated type as for an empty real one; an audit that asked for `DBMI` instead of `DBMI_TASK` missed 23 objects."
tags: ["migration", "overturned"]
x-idmc-id: "L-MIG-002"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v3 type filter is not validated: a wrong type name returns 0, not an error

`GET /public/core/v3/objects?q=type=='<X>'` returns the same clean `{"count":0,"objects":[]}` for a fabricated type as for an empty real one; an audit that asked for `DBMI` instead of `DBMI_TASK` missed 23 objects. Use exact type names (for example MTT, MAPPING, DTEMPLATE, DBMI_TASK, MI_TASK, PROCESS, TASKFLOW, WORKFLOW, RULE_SPECIFICATION, PROFILE, TOOL_CONNECTION, MCP_SERVER), or list unfiltered and group client-side. Never read count 0 as proof that a capability is absent. Supersedes [L-MIG-064](../migration/L-MIG-064.md).

# Evidence

fabricated types returned identical envelopes (2026-07-25); 23 objects found under the right type (2026-09-24/25)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-064](../migration/L-MIG-064.md)
