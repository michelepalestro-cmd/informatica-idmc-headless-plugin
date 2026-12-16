---
type: "IDMC Lesson"
title: "SharePoint Online connection: Attachment_File_Path is mandatory even to test, and a hosted runtime cannot move files with it"
description: "A SharePoint Online connection cannot be saved without `Attachment_File_Path`; on the Informatica Cloud Hosted Agent `/tmp` was accepted and the test passed."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-125"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SharePoint Online connection: Attachment_File_Path is mandatory even to test, and a hosted runtime cannot move files with it

A SharePoint Online connection cannot be saved without `Attachment_File_Path`; on the Informatica Cloud Hosted Agent `/tmp` was accepted and the test passed. But the connector stages file bytes in that folder on the agent (reads download every file there, writes read the bytes from it, [L-CONN-102](../connections/L-CONN-102.md), [L-CONN-107](../connections/L-CONN-107.md)), and nothing can place or collect files on the hosted runtime, so a document-library file write failed there. Run SharePoint file transfers on a Secure Agent with its own attachment folder, or move the file over Microsoft Graph from a CAI process (next lesson). The CDI connection URL is the site URL; the catalog connection uses the tenant root plus Subsite_URL ([L-CDGC-162](../cdgc/L-CDGC-162.md)).

# Evidence

Test 200 on the hosted runtime with /tmp; the file-write task failed there and ran on a Secure Agent / CAI (2026-10-16, 2026-10-17)[^evidence]

[^evidence]: Field evidence
