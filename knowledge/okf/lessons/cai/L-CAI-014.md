---
type: "IDMC Lesson"
title: "Prove a platform regression with a same-session asymmetry test"
description: "To show that a failure is server-side, make the identical call with the same session and endpoint on a case that should work and on the failing case (for example republish versus first publish)."
tags: ["cai", "process"]
x-idmc-id: "L-CAI-014"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove a platform regression with a same-session asymmetry test

To show that a failure is server-side, make the identical call with the same session and endpoint on a case that should work and on the failing case (for example republish versus first publish). A deterministic split, plus the vendor UI failing the same way, is the evidence a support ticket needs.

# Evidence

decisive 200/500 split reproduced with raw backend calls (2026-07-08)[^evidence]

[^evidence]: Field evidence
