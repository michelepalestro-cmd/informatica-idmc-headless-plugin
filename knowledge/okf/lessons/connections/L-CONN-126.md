---
type: "IDMC Lesson"
title: "A SharePoint Online read that fails with 'Operation failed: Documents is not found..' has a Graph-scoped refresh token"
description: "A mapping reading the document library 'Documents' failed with \"Operation failed: Documents is not found..\", and the object list of the same connection was empty."
tags: ["connections", "error"]
x-idmc-id: "L-CONN-126"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A SharePoint Online read that fails with 'Operation failed: Documents is not found..' has a Graph-scoped refresh token

A mapping reading the document library 'Documents' failed with "Operation failed: Documents is not found..", and the object list of the same connection was empty. The stored refresh token had last been redeemed with Microsoft Graph scopes, so the connector got a Graph-audience token for SharePoint REST ([L-CONN-100](../connections/L-CONN-100.md)). Redeem the refresh token once with scope `https://<tenant>.sharepoint.com/Sites.ReadWrite.All offline_access` (or `.default`), store the new refresh token in the connection (full-body update), and rerun. If another client (for example a process that calls Graph with the same app) redeems the same refresh token, give each audience its own refresh token. Refines [L-CONN-100](../connections/L-CONN-100.md).

# Evidence

Two failed runs with the quoted error; after the SharePoint-scoped refresh the task read 7 rows (2026-10-16)[^evidence]

[^evidence]: Field evidence
