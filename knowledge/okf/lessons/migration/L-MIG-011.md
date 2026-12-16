---
type: "IDMC Lesson"
title: "Import into a non-empty org with REUSE, then check the reused pairs"
description: "With `defaultConflictResolution: REUSE`, an object whose name and type already exist in the target is kept ('Reuse existing object'), nothing unrelated is overwritten, and bundle content comes from the target's own copy."
tags: ["migration", "decision"]
x-idmc-id: "L-MIG-011"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Import into a non-empty org with REUSE, then check the reused pairs

With `defaultConflictResolution: REUSE`, an object whose name and type already exist in the target is kept ('Reuse existing object'), nothing unrelated is overwritten, and bundle content comes from the target's own copy. The reused copy may be older than the source, so compare every reused pair whose source changed recently, or re-import that object with OVERWRITE. Test-import a small set first (a template plus one task).

# Evidence

34 reused pairs, 9 verified by runtime evidence (2026-09-28)[^evidence]

[^evidence]: Field evidence
