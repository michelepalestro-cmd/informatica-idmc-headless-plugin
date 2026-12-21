---
type: "IDMC Lesson"
title: "Managed MCP server URL template and preview prefix"
description: "Managed servers resolve as `https://<prefix>-<podLocation>-mcp.<domain>.informaticacloud.com/mcp-servers/public/<name>`."
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-138"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Managed MCP server URL template and preview prefix

Managed servers resolve as `https://<prefix>-<podLocation>-mcp.<domain>.informaticacloud.com/mcp-servers/public/<name>`. The names are dqverifyaddress, cdgcsearchmetadata, searchcustomer, dataprovisioning and jobmanagement. The prefix is `a2e-prod` by default and `a2e-preview-c360` on the preview domain, and podLocation is the first label of the login serverUrl. Clients connect with `npx mcp-remote <url> --header IDS-SESSION-ID:<sid>`. A proxy opened SSE first and fell back to streamable HTTP. Refines [L-AUTH-017](../auth/L-AUTH-017.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
