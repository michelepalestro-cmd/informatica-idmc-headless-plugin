---
type: "IDMC Lesson"
title: "Where MCP fits: enumerate the real registry, then choose REST or MCP per call"
description: "MCP is a calling convention, not a network position: it never replaces a Secure Agent, never reaches a private database the agent cannot, and its backing calls still bill IPUs."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-011"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where MCP fits: enumerate the real registry, then choose REST or MCP per call

MCP is a calling convention, not a network position: it never replaces a Secure Agent, never reaches a private database the agent cannot, and its backing calls still bill IPUs. Before calling anything MCP-walled, list the org's managed servers (`GET https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/mcp-servers?type=MANAGED`; one org exposed 19 servers and about 140 tools) instead of reasoning from the servers wired into your session. Prefer REST for writes and for anything REST already does; use MCP where it adds something (lineage reads, fuzzy identity match, the hosted DQ agent on uploaded files, address verification) or as one uniform tool surface through a local gateway that holds a single OAuth client. Check which org and host a locally configured MCP server logs in to before trusting an empty answer: one local server was pointed at a different org and showed nothing.

# Evidence

An early 'most capabilities walled' verdict came from the two servers wired into a session; the full registry falsified several walls[^evidence]

[^evidence]: Field evidence
