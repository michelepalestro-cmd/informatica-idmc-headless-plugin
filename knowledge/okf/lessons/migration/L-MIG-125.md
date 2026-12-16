---
type: "IDMC Lesson"
title: "Strip CurrentServerDateTime from exported CAI XML before committing: the package still imports with checksumValid=true"
description: "Every CAI XML in a v3 export package (`*.PROCESS.xml`, `*.GUIDE.xml`, `*.AI_CONNECTION.xml`, `*.AI_SERVICE_CONNECTOR.xml`, `*.PROCESS_OBJECT.xml`) ends with `<types1:CurrentServerDateTime>...</types1:CurrentServerDateTi…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-125"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Strip CurrentServerDateTime from exported CAI XML before committing: the package still imports with checksumValid=true

Every CAI XML in a v3 export package (`*.PROCESS.xml`, `*.GUIDE.xml`, `*.AI_CONNECTION.xml`, `*.AI_SERVICE_CONNECTOR.xml`, `*.PROCESS_OBJECT.xml`) ends with `<types1:CurrentServerDateTime>...</types1:CurrentServerDateTime>` after `</types1:Item>`, the server clock at export time, so each export shows every file as changed in Git. Remove that one line (match any namespace prefix: `^[ \t]*<\w+:CurrentServerDateTime>[^<]*</\w+:CurrentServerDateTime>[ \t]*\r?\n?`) when expanding; keep `CreationDate`, `ModificationDate` and `PublicationDate`. Regenerate `exportPackage.chksum` for the files you changed ([L-MIG-019](../migration/L-MIG-019.md)). Verified live: a 12-object export, stripped in 13 XML files, re-zipped and imported 28 objects SUCCESSFUL with `checksumValid=true`.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
