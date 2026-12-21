---
type: "IDMC Lesson"
title: "MCP and CLAIRE hosts and the credentials they take"
description: "The managed-MCP registry and OAuth clients live on `https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/{mcp-servers,oauth2clients}` with `IDS-SESSION-ID` set to a v3 session."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-017"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP and CLAIRE hosts and the credentials they take

The managed-MCP registry and OAuth clients live on `https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/{mcp-servers,oauth2clients}` with `IDS-SESSION-ID` set to a v3 session. Managed servers answered on `https://mcp.<domain>.informaticacloud.com/mcp-servers/public/<context>` with a Bearer token from `https://<domain>.informaticacloud.com/authz-service/oauth/token` (client credentials) or with an identity JWT (`client_id=idmc_api`) plus `IDS-SESSION-ID`; the April 2026 vendor guide shows `a2e-prod-<pod>-mcp.<domain>` and three methods (session id, JWT, OAuth). OAuth tokens default to 5 minutes (configurable 5 to 1,440). CLAIRE GPT runs on `claire-gpt.<domain>`, and the CLAIRE agent MCP at `<claire_api_url>/claire-orchestrator-ai-agent/api/v1/mcp` with an identity JWT.

# Evidence

19 managed servers listed, an OAuth client created (201) and tool calls answered (2026-09-21/28); vendor MCP guide pp.12-18 (April 2026); CLAIRE GPT chat 201 in the UI (2026-07-09)[^evidence]

[^evidence]: Field evidence
