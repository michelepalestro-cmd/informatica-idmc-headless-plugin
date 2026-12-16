---
type: "IDMC Lesson"
title: "Three ways to authenticate to managed MCP servers, and the privileges they need"
description: "Session ID: IDS-SESSION-ID: `<sessionId>`."
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-023"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Three ways to authenticate to managed MCP servers, and the privileges they need

Session ID: IDS-SESSION-ID: `<sessionId>`. JWT: Authorization: Bearer `<jwt>`, minted like the data360 token (30 minutes). OAuth 2.0 client credentials: Authorization: Bearer `<token>` from `https://<domain>.informaticacloud.com/authz-service/oauth/token`, recommended for production because the agent never holds a user's IDMC credentials; a federated variant uses an IdP-issued JWT and needs the org on SAML with SAML users and the IdP's authorization server registered through the Administrator REST 'Identity providers' resource. The feature privileges Execute Managed MCP Servers and View Managed MCP Servers, and the asset privileges MCP Server and Deployed MCP Server (for composite servers), are held by Admin and Designer by default; Operator can run but not create composite servers.

# Evidence

Vendor guide pp.12-20; the token URL was used by a working gateway on 2026-09-28[^evidence]

[^evidence]: Field evidence
