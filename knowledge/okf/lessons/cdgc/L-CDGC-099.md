---
type: "IDMC Lesson"
title: "MCP for Marketplace: the Data Provisioning server"
description: "The managed Data Provisioning MCP server offers `list_data_collections`, `list_delivery_targets` (which returns collection detail, not a target list) and `checkout_data_order` (dataCollectionId, justification, targetRef…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-099"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP for Marketplace: the Data Provisioning server

The managed Data Provisioning MCP server offers `list_data_collections`, `list_delivery_targets` (which returns collection detail, not a target list) and `checkout_data_order` (dataCollectionId, justification, targetRef), which raises a governed access request. A small local stdio MCP shim over the public API can expose the same three actions to Claude.

# Evidence

Vendor MCP catalog; a local shim registered and used[^evidence]

[^evidence]: Field evidence
