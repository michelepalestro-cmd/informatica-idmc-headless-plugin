---
type: "IDMC Lesson"
title: "Rule recommendation only matches rules already in the repository: use generation for new controls"
description: "'Recommend data quality rules for the C1, C2 ..."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-098"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rule recommendation only matches rules already in the repository: use generation for new controls

'Recommend data quality rules for the C1, C2 ... columns of the <system> table <table>' pairs the named columns with existing repository rules only; columns with no matching rule come back as 'No matching data quality rules were found'. For a new control (a positive amount, a percent range, a value list, no future dates), use rule generation from one sentence or a policy file ([L-MCP-099](../claire-mcp/L-MCP-099.md)), then bind it. Recommendation is the right tool once the repository holds the rule family. Still name the columns ([L-MCP-086](../claire-mcp/L-MCP-086.md)).

# Evidence

Recommendation on two operational tables: 0 rules for one, only the 2 email rules for the other[^evidence]

[^evidence]: Field evidence
