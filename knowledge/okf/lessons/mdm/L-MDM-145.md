---
type: "IDMC Lesson"
title: "Match, search index, ingress and file import jobs need Informatica's own processes published in the org"
description: "In a fresh org the processes behind the jobs (MDMMatchMerge, MDMSearchIndex, MDMIngress, MDEFileImport) were present but not published, and no job could start."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-145"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Match, search index, ingress and file import jobs need Informatica's own processes published in the org

In a fresh org the processes behind the jobs (MDMMatchMerge, MDMSearchIndex, MDMIngress, MDEFileImport) were present but not published, and no job could start. Publish them in Application Integration; undo by unpublishing.

# Evidence

Jobs refused before and started after publishing (2026-12-23)[^evidence]

[^evidence]: Field evidence
