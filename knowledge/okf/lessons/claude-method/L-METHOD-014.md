---
type: "IDMC Lesson"
title: "Patches are anchored and idempotent; prove a patch chain by re-running it on its own output"
description: "Change live code and generated artifacts only by edits on exact anchors: skip when the new text is already present; otherwise require the anchor to occur exactly N times and fail with \"file changed since the plan; re-re…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-014"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Patches are anchored and idempotent; prove a patch chain by re-running it on its own output

Change live code and generated artifacts only by edits on exact anchors: skip when the new text is already present; otherwise require the anchor to occur exactly N times and fail with "file changed since the plan; re-read it" if it does not. When several patches rewrite one artifact, keep ONE canonical chain in a fixed order, add "also accept the later rewrite" markers, normalize encodings (CRLF, encoded newlines) before comparing, rename superseded scripts so nobody runs them, and prove the chain on a fresh download of the published artifact: every step must SKIP and the bytes must be identical. Fold the chain into the generator when you can.

# Evidence

A 15-step chain was a byte-identical no-op on the live artifact after the fixes[^evidence]

[^evidence]: Field evidence
