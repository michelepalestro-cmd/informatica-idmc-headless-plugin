---
type: "IDMC Lesson"
title: "The runtime can serve the previous version for about 20 s after a publish"
description: "Right after a publish ends SUCCESS, calls can still reach the old version for a few seconds (about 20 s observed)."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-011"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The runtime can serve the previous version for about 20 s after a publish

Right after a publish ends SUCCESS, calls can still reach the old version for a few seconds (about 20 s observed). A verifier should retry (for example up to 12 times, 10 s apart) before it declares a redeploy failed, or it will roll back a good change.

# Evidence

redeploy verifications (2026-09-28)[^evidence]

[^evidence]: Field evidence
