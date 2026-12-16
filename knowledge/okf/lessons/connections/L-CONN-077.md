---
type: "IDMC Lesson"
title: "'Unable to load driver' on JDBC V2 needs the Administrator upload-JAR flow; a file copy is never enough"
description: "After copies into several folders and restarts failed, the working hypothesis was that upload-JAR writes org-side metadata a copy cannot."
tags: ["connections", "wall"]
x-idmc-id: "L-CONN-077"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-051.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Unable to load driver' on JDBC V2 needs the Administrator upload-JAR flow; a file copy is never enough

After copies into several folders and restarts failed, the working hypothesis was that upload-JAR writes org-side metadata a copy cannot. File copies into the canonical directory plus a restart loaded drivers on 2026-08-19 and 2026-09-28. Was believed 2026-07-26 to 2026-08-18; overturned by [L-CONN-051](../connections/L-CONN-051.md).

# Evidence

Driver loaded with no UI upload (2026-08-19, 2026-09-28)[^evidence]

[^evidence]: Field evidence
