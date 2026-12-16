---
type: "IDMC Lesson"
title: "CDI SharePoint Online connector: a Graph-scoped refresh token gives 0 objects while Test Connection passes"
description: "The CDI Sharepoint Online connector calls SharePoint's own REST API (`https://<tenant>.sharepoint.com/sites/<site>/_api/...`), not Microsoft Graph, and renews its delegated token without asking for a scope, so it receiv…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-100"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDI SharePoint Online connector: a Graph-scoped refresh token gives 0 objects while Test Connection passes

The CDI Sharepoint Online connector calls SharePoint's own REST API (`https://<tenant>.sharepoint.com/sites/<site>/_api/...`), not Microsoft Graph, and renews its delegated token without asking for a scope, so it receives a token for whatever resource the stored refresh token was minted for. With a refresh token minted for Graph every metadata call answers 401: the object picker shows 0 objects and a refresh gives `infa.cloud.OBJECT_SEARCH_FAILED`, yet Test Connection passes. Mint the refresh token for `https://<tenant>.sharepoint.com/.default offline_access` (redeeming an existing refresh token of the same app registration with that scope works headless, no sign-in) and store it in the connection.

# Evidence

401 on every _api call and 0 objects with the Graph token; the SharePoint-scoped token listed all objects of the site[^evidence]

[^evidence]: Field evidence
