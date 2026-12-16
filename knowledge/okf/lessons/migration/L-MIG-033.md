---
type: "IDMC Lesson"
title: "A tag-scoped export misses untagged objects: cross-check folders and references"
description: "Objects created in a UI or by another tool may never have been tagged (for example an MCP_SERVER and a TOOL_CONNECTION with no dependency links)."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-033"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A tag-scoped export misses untagged objects: cross-check folders and references

Objects created in a UI or by another tool may never have been tagged (for example an MCP_SERVER and a TOOL_CONNECTION with no dependency links). Cross-check the tag scope against the folder paths and the references graph, and export the stragglers as a second package imported with the main one.

# Evidence

a read-only cross-check found 2 untagged objects in scope (2026-09-28)[^evidence]

[^evidence]: Field evidence
