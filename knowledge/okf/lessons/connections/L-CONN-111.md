---
type: "IDMC Lesson"
title: "A delegated SharePoint token carries the CONSENTED scopes, not the ones the app registration lists; SharePoint REST then shows read-only effective permissions and every write is 403"
description: "An Entra app can list Files.ReadWrite.All / Sites.ReadWrite.All in its API permissions while only the read scopes were ever consented: the refresh-token grant returns scp = Files.Read.All Sites.Read.All for both the Gra…"
tags: ["connections", "fact", "403"]
x-idmc-id: "L-CONN-111"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A delegated SharePoint token carries the CONSENTED scopes, not the ones the app registration lists; SharePoint REST then shows read-only effective permissions and every write is 403

An Entra app can list Files.ReadWrite.All / Sites.ReadWrite.All in its API permissions while only the read scopes were ever consented: the refresh-token grant returns scp = Files.Read.All Sites.Read.All for both the Graph and the SharePoint audience, and asking for a write scope on refresh fails AADSTS65001 (no consent). With that token, /_api/web/EffectiveBasePermissions shows View/Open only (no AddListItems) even for a user who can write in the browser, Graph POST .../children and SharePoint REST /_api/web/folders both answer 403 accessDenied, and an app-only (client credentials) token has no roles and gets 401. So 'the connector can't write' is a consent question: decode the token's scp (and roles) before blaming the connector, then ask the tenant admin for 'Grant admin consent' on the scopes the app already lists (tenants that block user consent need the admin).

# Evidence

2 refresh tokens x 3 audiences decoded; 65001 on the write scope; EffectiveBasePermissions Low=136515681 (View, Open, AddAndCustomizePages only); Graph + REST folder create 403; app-only 401[^evidence]

[^evidence]: Field evidence
