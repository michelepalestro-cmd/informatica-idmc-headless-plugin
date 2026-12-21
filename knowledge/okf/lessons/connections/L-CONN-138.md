---
type: "IDMC Lesson"
title: "The SharePoint Online connector's UniqueId is the same GUID SharePoint uses in its own file links"
description: "The `UniqueId` field the CDI SharePoint Online source returns for a file equals the file GUID inside SharePoint's own document web links."
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-138"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-07"}]
stale_after: "2027-02-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The SharePoint Online connector's UniqueId is the same GUID SharePoint uses in its own file links

The `UniqueId` field the CDI SharePoint Online source returns for a file equals the file GUID inside SharePoint's own document web links. Use it as the stable document key between the connector's rows, links shown in a dashboard, and Microsoft Graph lookups, instead of the path or name, which change on rename or move.

# Evidence

Connector UNIQUE_ID compared with the GUIDs in the library's web links for the xlsx and csv files: identical (2026-10-07)[^evidence]

[^evidence]: Field evidence
