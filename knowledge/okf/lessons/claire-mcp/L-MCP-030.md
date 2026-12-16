---
type: "IDMC Lesson"
title: "Informatica agent tools return a JSON-RPC envelope inside the text content"
description: "An agent tool's result.content[].text can itself be a JSON-RPC message whose result.content[].text is another one: unwrap up to three levels (or read result.structuredContent) before parsing."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-030"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Informatica agent tools return a JSON-RPC envelope inside the text content

An agent tool's result.content[].text can itself be a JSON-RPC message whose result.content[].text is another one: unwrap up to three levels (or read result.structuredContent) before parsing. If a tool rejects a JSON-RPC-shaped (nested) argument with a validation error, retry with the plain argument object.

# Evidence

Unwrap and fallback logic in a working client[^evidence]

[^evidence]: Field evidence
