---
type: "IDMC Lesson"
title: "Claude Desktop keeps MCP servers alive across chats"
description: "New Chat in Claude Desktop does not reset CLAIRE's server-side context, because the MCP server keeps running across chats; that is why new_conversation must be the first action of every chat."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-039"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Claude Desktop keeps MCP servers alive across chats

New Chat in Claude Desktop does not reset CLAIRE's server-side context, because the MCP server keeps running across chats; that is why new_conversation must be the first action of every chat. Skipping it leaks context between conversations.

# Evidence

Live behaviour[^evidence]

[^evidence]: Field evidence
