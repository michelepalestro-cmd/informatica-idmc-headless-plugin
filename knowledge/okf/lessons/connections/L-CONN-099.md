---
type: "IDMC Lesson"
title: "Microsoft Graph facts for a SharePoint document-library pickup: delta has no paths, downloadUrl comes with listings, version labels and older versions are readable"
description: "Graph delta responses on a SharePoint drive omit parentReference.path: use delta only as the trigger and a /children listing for paths."
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-099"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Microsoft Graph facts for a SharePoint document-library pickup: delta has no paths, downloadUrl comes with listings, version labels and older versions are readable

Graph delta responses on a SharePoint drive omit parentReference.path: use delta only as the trigger and a /children listing for paths. /children (without $select) returns @microsoft.graph.downloadUrl, a short-lived pre-authenticated link. The SharePoint version label ('2.0') comes from ?$expand=listItem($expand=fields($select=_UIVersionString)); /items/<id>/versions/<versionId>/content downloads an earlier version, which lets a demo reset restore its baseline documents after people re-upload new versions with read-only access. A delegated refresh token for read-only scopes works headless once an admin has consented the app.

# Evidence

One live SharePoint Online tenant: 27-document library listed, downloaded, version-labelled and restored repeatedly.[^evidence]

[^evidence]: Field evidence
