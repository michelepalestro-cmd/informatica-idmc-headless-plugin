---
type: "IDMC Lesson"
title: "MCP Toolbox tool descriptions steer the agent's SQL: name the real warehouse project"
description: "An agent writes fully qualified table names from the tool description."
tags: ["claire-mcp", "gotcha", "403"]
x-idmc-id: "L-MCP-085"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP Toolbox tool descriptions steer the agent's SQL: name the real warehouse project

An agent writes fully qualified table names from the tool description. If a description names a project that is not the one in the Toolbox source (for example after an app rename: warehouse project ids cannot be renamed), every query fails with 403 'Access Denied … or perhaps it does not exist', although the service account is fine. Keep the source's `project:` and the text of every description identical, and after any rename test one real SQL call per source: a green dataset listing does not prove the SQL tool works. Extends [L-MCP-016](../claire-mcp/L-MCP-016.md).

# Evidence

403 'Access Denied … or perhaps it does not exist' on the name in the description, 200 with the source's project id; dataset listing worked throughout (2026-09-30)[^evidence]

[^evidence]: Field evidence
