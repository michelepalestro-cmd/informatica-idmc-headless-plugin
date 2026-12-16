---
type: "IDMC Lesson"
title: "An MCP OAuth client secret is shown once: write it straight to a 0600 file, recreate the client if it leaks"
description: "The create call (like the UI wizard) returns the client secret once."
tags: ["claire-mcp", "security"]
x-idmc-id: "L-MCP-019"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An MCP OAuth client secret is shown once: write it straight to a 0600 file, recreate the client if it leaks

The create call (like the UI wizard) returns the client secret once. Write it with os.open(path, O_CREAT|O_TRUNC, 0o600) into an env file holding IDMC_CLIENT_ID, IDMC_CLIENT_SECRET, `IDMC_TOKEN_URL=https://<domain>.informaticacloud.com/authz-service/oauth/token` and `MCP_BASE=https://mcp.<domain>.informaticacloud.com/mcp-servers/public/` without printing any of it, and mask the password in echoed errors. If even a prefix of the secret reaches a log, delete the client and recreate it; disabling a client stops token issuance without deleting it.

# Evidence

A secret prefix reached a local log once; the client was deleted and recreated[^evidence]

[^evidence]: Field evidence
