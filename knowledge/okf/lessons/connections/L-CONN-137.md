---
type: "IDMC Lesson"
title: "SharePoint Online CDI source: adding fields the connector's object metadata does not list kills the run with 'DTM process terminated unexpectedly'"
description: "A SharePoint document-library source exposes a fixed field list in its imported metadata (for files: TimeCreated, UniqueId, Exists, ServerRelativeUrl, TimeLastModified, ItemCount, ProgID, Name, WelcomePage and a few mor…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-137"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-07"}]
stale_after: "2027-02-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SharePoint Online CDI source: adding fields the connector's object metadata does not list kills the run with 'DTM process terminated unexpectedly'

A SharePoint document-library source exposes a fixed field list in its imported metadata (for files: TimeCreated, UniqueId, Exists, ServerRelativeUrl, TimeLastModified, ItemCount, ProgID, Name, WelcomePage and a few more). Adding other SP.File properties to the source by hand in the IMF (for example Length and UIVersionLabel, hoping the connector maps them by name) imported and validated, but the run failed at once with 0 rows: 'Internal error. The DTM process terminated unexpectedly.' Re-importing the previous export restored the run. Read only the fields the connector lists; get size and version from another path (the connector's downloaded file, Microsoft Graph from a CAI process, or the library's list item fields). This is a second cause of that error besides the login failure in [L-CONN-109](../connections/L-CONN-109.md). Refines [L-CONN-109](../connections/L-CONN-109.md).

# Evidence

Run with the two extra fields: state 3, 0/0 rows, DTM terminated; rollback import then 33/33 rows SUCCESS (2026-10-07)[^evidence]

[^evidence]: Field evidence
