---
type: "IDMC Lesson"
title: "A SharePoint Online connection is created with type TOOLKIT, not TOOLKIT_CCI: TOOLKIT_CCI fails in the cloud with 'argument \"content\" is null'"
description: "The general rule creates connections with type TOOLKIT_CCI and the connector name in instanceName (L-CONN-001), but a v2 `POST /api/v2/connection` for the 'Sharepoint Online' connector with type TOOLKIT_CCI failed in th…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-128"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A SharePoint Online connection is created with type TOOLKIT, not TOOLKIT_CCI: TOOLKIT_CCI fails in the cloud with 'argument "content" is null'

The general rule creates connections with type TOOLKIT_CCI and the connector name in instanceName ([L-CONN-001](../connections/L-CONN-001.md)), but a v2 `POST /api/v2/connection` for the 'Sharepoint Online' connector with type TOOLKIT_CCI failed in the cloud with `argument "content" is null` and never reached the agent. The same body with type `TOOLKIT` created the connection, and its test reached SharePoint: the test passed with a valid delegated refresh token and failed with a deliberately wrong one, so the test is real. The connection fields are Client_Id, Client_Secret, Refresh_Token, Redirect_URL, URL (the site URL), Subsite_URL and Attachment_File_Path ([L-CONN-125](../connections/L-CONN-125.md)); the refresh token must be minted for SharePoint, not Microsoft Graph ([L-CONN-100](../connections/L-CONN-100.md)).

# Evidence

TOOLKIT_CCI create failed with the null-content error; TOOLKIT create succeeded, test passed, and a negative test with a bogus token failed (2026-10-06)[^evidence]

[^evidence]: Field evidence
