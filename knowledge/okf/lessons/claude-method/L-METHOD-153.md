---
type: "IDMC Lesson"
title: "A guard that greps a package zip's raw bytes for a marker never fires: entries are deflate-compressed, so scan each decompressed entry"
description: "An import step meant to refuse IDMC packages built offline (with placeholder ids) searched the zip file's bytes for the placeholder marker and always passed, because zip entries are compressed."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-153"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-14"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-14"}]
stale_after: "2027-02-11"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A guard that greps a package zip's raw bytes for a marker never fires: entries are deflate-compressed, so scan each decompressed entry

An import step meant to refuse IDMC packages built offline (with placeholder ids) searched the zip file's bytes for the placeholder marker and always passed, because zip entries are compressed. Open the package with `zipfile`, read every entry (the IMF JSON and the manifest files) and search the decompressed text, refusing the import if any entry contains the marker. Test the guard with a deliberately offline-built package, the way a secret scanner is tested with a planted fake value.

# Evidence

2026-10-14: bug found by a reviewing subagent; after the fix an offline-built package was refused and the 13-step offline self-check still passed[^evidence]

[^evidence]: Field evidence
