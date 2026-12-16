---
type: "IDMC Lesson"
title: "Wrap a REST flow such as Data Marketplace ordering as a small stdio MCP server"
description: "A local stdio MCP shim can expose list_data_collections, list_delivery_targets and checkout_data_order over the public Marketplace API with self-refreshing session auth, registered in Claude Code at user scope, so an ag…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-017"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Wrap a REST flow such as Data Marketplace ordering as a small stdio MCP server

A local stdio MCP shim can expose list_data_collections, list_delivery_targets and checkout_data_order over the public Marketplace API with self-refreshing session auth, registered in Claude Code at user scope, so an agent can place governed data orders conversationally.

# Evidence

Shim registered and used[^evidence]

[^evidence]: Field evidence
