---
type: "IDMC Lesson"
title: "Hold MCP credentials in a secret manager, one vault item per role"
description: "MCP servers should hold no plaintext credential: read it from a secret manager at start (for example op read '`op://<vault>/<item>/<field>`', about 2-3 s with a biometric prompt)."
tags: ["claire-mcp", "security"]
x-idmc-id: "L-MCP-048"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-07-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Hold MCP credentials in a secret manager, one vault item per role

MCP servers should hold no plaintext credential: read it from a secret manager at start (for example op read '`op://<vault>/<item>/<field>`', about 2-3 s with a biometric prompt). Keep one item per role (parent org, governance sub-org admin, MDM analyst, MDM developer) so that 'why does this 403' becomes a login choice rather than a debugging session.

# Evidence

A reference fleet document[^evidence]

[^evidence]: Field evidence
