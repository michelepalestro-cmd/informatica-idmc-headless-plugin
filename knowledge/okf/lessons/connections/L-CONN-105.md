---
type: "IDMC Lesson"
title: "Renaming a connection in place: re-supply its secrets, URL-quote name lookups, and rename every builder keyed by name"
description: "`POST /api/v2/connection/<connId>` with the full GET body (audit fields removed) and a new `name` renames in place; the id, and every task and catalog source bound to it, are unchanged."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-105"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Renaming a connection in place: re-supply its secrets, URL-quote name lookups, and rename every builder keyed by name

`POST /api/v2/connection/<connId>` with the full GET body (audit fields removed) and a new `name` renames in place; the id, and every task and catalog source bound to it, are unchanged. Connections with no stored secret (a key-pair connection whose key is a file on the agent, a flat-file connection) need nothing else. OAuth connections (for example SharePoint Online: `Client_Secret`, `Refresh_Token`) come back masked and must be re-supplied ([L-CONN-007](../connections/L-CONN-007.md)). Redeem the stored refresh token against the identity provider first, without printing it: a dead token would leave the connection broken until someone signs in interactively. Names with spaces and dots are accepted; `GET /api/v2/connection/name/<name>` then needs the name URL-quoted. Update every idempotent builder and generator profile that looks the connection up by name in the same change: a mapping-package profile lists the connection by name and v2 id, and a builder keyed by name would create a duplicate on its next run. Test each connection afterwards.

# Evidence

5 connections renamed twice (2 key/file based, 3 OAuth with secrets re-supplied after a live token check); all 5 connection tests success; by-name lookup 200 with the quoted name[^evidence]

[^evidence]: Field evidence
