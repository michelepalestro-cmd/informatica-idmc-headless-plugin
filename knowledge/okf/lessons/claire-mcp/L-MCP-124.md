---
type: "IDMC Lesson"
title: "Check community MCP shims for disabled TLS verification before reusing them"
description: "A field-distributed stdio MCP shim for the CLAIRE agent and DQ servers was found creating its HTTPS context with `ssl.CERT_NONE` and `check_hostname=False`, so it would accept any certificate for the identity and API ho…"
tags: ["claire-mcp", "security"]
x-idmc-id: "L-MCP-124"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check community MCP shims for disabled TLS verification before reusing them

A field-distributed stdio MCP shim for the CLAIRE agent and DQ servers was found creating its HTTPS context with `ssl.CERT_NONE` and `check_hostname=False`, so it would accept any certificate for the identity and API hosts it sends the IDMC user's credentials to. Before wiring any third-party shim into an MCP client, grep it for `CERT_NONE`, `check_hostname`, `verify=False` and `_create_unverified_context`, restore default verification (or pin a CA bundle behind a corporate proxy), and check that it reads credentials from a 0600 file or the environment rather than its arguments ([L-METHOD-001](../claude-method/L-METHOD-001.md)).

# Evidence

Code inspection of the shim in use; flagged before reuse elsewhere[^evidence]

[^evidence]: Field evidence
