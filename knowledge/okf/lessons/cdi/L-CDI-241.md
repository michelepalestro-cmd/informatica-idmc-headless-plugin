---
type: "IDMC Lesson"
title: "Archive every version, read only the newest: '<title> (vN).<ext>' in the archive, ROW_NUMBER per document in the file-list view"
description: "When a document is attached again upstream as a new version, archive it next to the first one as '<title> (v2).<ext>' (the library connector never overwrites, L-CONN-107) and make the file list the readers use keep one…"
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-241"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Archive every version, read only the newest: '<title> (vN).<ext>' in the archive, ROW_NUMBER per document in the file-list view

When a document is attached again upstream as a new version, archive it next to the first one as '<title> (v2).<ext>' (the library connector never overwrites, [L-CONN-107](../connections/L-CONN-107.md)) and make the file list the readers use keep one row per document: QUALIFY ROW_NUMBER() OVER (PARTITION BY <folder>, REGEXP_REPLACE(<name>, ' [(]v[0-9]+[)]', '') ORDER BY <version number> DESC NULLS LAST, <modified> DESC) = 1. Every reader that filters its Bronze on that list then sees exactly the newest version, and taking the version out of play restores the previous one.

# Evidence

what-if: v2 in play -> the decision flips to the corrected copy; v2 out of play -> back (real runs)[^evidence]

[^evidence]: Field evidence
