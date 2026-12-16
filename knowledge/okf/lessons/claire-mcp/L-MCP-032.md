---
type: "IDMC Lesson"
title: "A local MCP shim failing with KeyError 'userInfo' is a failed login, not an MCP fault"
description: "A shim that logs in and reads response['userInfo'] without checking the status throws KeyError 'userInfo' whenever the login fails (wrong host, wrong org, stale password)."
tags: ["claire-mcp", "gotcha", "IDS_085", "IDS_086"]
x-idmc-id: "L-MCP-032"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A local MCP shim failing with KeyError 'userInfo' is a failed login, not an MCP fault

A shim that logs in and reads response['userInfo'] without checking the status throws KeyError 'userInfo' whenever the login fails (wrong host, wrong org, stale password). Override the login URL, JWT URL, MCP URL and credentials through environment variables instead of hard-coding them, surface the login error code (IDS_085 for the wrong domain or pod, IDS_086 for a locked account), and stop after one rejected attempt.

# Evidence

The error disappeared after the shim was re-pointed by environment override[^evidence]

[^evidence]: Field evidence
