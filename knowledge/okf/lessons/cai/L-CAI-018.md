---
type: "IDMC Lesson"
title: "Change a live process safely: export, swap only the target XML, re-hash, import OVERWRITE, publish, verify, roll back"
description: "(1) Find the IDMC object id with `GET /public/core/v3/objects?q=type=='PROCESS'` and export that one object (`includeDependencies:false`); keep the zip as the undo."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-018"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Change a live process safely: export, swap only the target XML, re-hash, import OVERWRITE, publish, verify, roll back

(1) Find the IDMC object id with `GET /public/core/v3/objects?q=type=='PROCESS'` and export that one object (`includeDependencies:false`); keep the zip as the undo. (2) Replace only what changes (the whole `<process ...>...</process>` element, or single `<operation to="...">` expressions) with whitespace-tolerant regexes, because the export is pretty-printed, and assert exactly one replacement each. (3) Recompute only the changed files' SHA-256 lines in `exportPackage.chksum` (upper-case hex; spaces in paths appear as `\ `). (4) Import with `defaultConflictResolution: OVERWRITE`, publish, run side-effect-free verification cases, and re-import the saved zip in the same run if any case fails. Add new inputs as optional parameters so existing callers keep working.

# Evidence

two live processes changed and verified 10/10 and 15/15 cases, one attempt auto-rolled back by the verifier (2026-09-28)[^evidence]

[^evidence]: Field evidence
