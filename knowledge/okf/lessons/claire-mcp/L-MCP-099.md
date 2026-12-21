---
type: "IDMC Lesson"
title: "Rules from a policy file: start the prompt 'This file is a data quality policy with one rule per line.'"
description: "Attach a plain-text policy (one rule per line) and send 'This file is a data quality policy with one rule per line."
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-099"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rules from a policy file: start the prompt 'This file is a data quality policy with one rule per line.'

Attach a plain-text policy (one rule per line) and send 'This file is a data quality policy with one rule per line. Generate data quality rules from this file.' The bare 'Generate data quality rules from this file.' was misrouted once in three runs: it profiled the file as data and found 'no candidate rules'. Each rule is generated and tested in about 5 minutes for the set, and rules that already exist are deduplicated on every run. For one-sentence rules, name the system, table and column ('... the COLUMN column in the SYSTEM table TABLE ...'): a sentence with no table asked for a data source 2 of 3 times, while a named column went straight to the plan (about 3-4 minutes, tested 100%). Stop at the Publish prompt unless you mean to publish ([L-MCP-096](../claire-mcp/L-MCP-096.md)).

# Evidence

Policy file: 2 of 3 with the plain wording, 1 of 1 with the policy sentence; 6 one-sentence rules tested at 100%[^evidence]

[^evidence]: Field evidence
