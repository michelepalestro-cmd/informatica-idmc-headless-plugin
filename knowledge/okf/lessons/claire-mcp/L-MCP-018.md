---
type: "IDMC Lesson"
title: "MCP OAuth clients can be created headless through a2e-mcp-asset-mgmt-svc oauth2clients"
description: "POST `https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/oauth2clients` with IDS-SESSION-ID: `<v3_session>` and body {providerType 'IDMC_MCP', clientName, description, credentials {username, passwor…"
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-018"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP OAuth clients can be created headless through a2e-mcp-asset-mgmt-svc oauth2clients

POST `https://hdm.<domain>.informaticacloud.com/a2e-mcp-asset-mgmt-svc/api/v1/oauth2clients` with IDS-SESSION-ID: `<v3_session>` and body {providerType 'IDMC_MCP', clientName, description, credentials {username, password}, accessTimeout `<minutes>`, enabled true, mcpServers [{id, name, serverEndpointUrl, context, serverPolicy null}, ...]} returns 201 with clientId and clientSecret. Other shapes did not create a client (mcpServersDetails, mcpServerIds, servers, resources). List with GET ...?type=IDMC_MCP&page=1&size=50&sortBy=lastModifiedDate&sortOrder=desc&grantType=client_credentials (content[]); delete with DELETE `.../oauth2clients/<clientId>`. The route was found by recording the UI's own requests while a client was created.

# Evidence

201; a gateway then got a 24 h token and listed 83 Informatica tools; verify_address answered Status Ok[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-072](../claire-mcp/L-MCP-072.md)
