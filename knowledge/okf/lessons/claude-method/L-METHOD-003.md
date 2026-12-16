---
type: "IDMC Lesson"
title: "Cache the session for at most 25 minutes and log in again exactly once on a 401"
description: "The v2 `icSessionId` (and any JWT minted from it) dies about 30 minutes after it is granted, whatever the activity."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-003"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cache the session for at most 25 minutes and log in again exactly once on a 401

The v2 `icSessionId` (and any JWT minted from it) dies about 30 minutes after it is granted, whatever the activity. Cache `{sid, serverUrl, orgId, t}` in a 0600 file and log in again when the cache is older than 1500 s (one helper refreshes at 24 min); keep a separate cache for the v3 `sessionId` used by catalog, profiling and MCP-management calls. On an API 401, delete the cache and log in exactly once more, then return the error. A long-running service does the same in memory.

# Evidence

Stable across the host tooling and a full org-to-org migration; the absolute 30-minute death was observed repeatedly[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-METHOD-099](../claude-method/L-METHOD-099.md)
