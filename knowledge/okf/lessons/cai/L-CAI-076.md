---
type: "IDMC Lesson"
title: "A stopped Process Server can be started from the agent host"
description: "When the engine binaries are already installed, a stopped Process Server can be started on the agent host (or toggled in the console) even though no REST call starts a service."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-076"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A stopped Process Server can be started from the agent host

When the engine binaries are already installed, a stopped Process Server can be started on the agent host (or toggled in the console) even though no REST call starts a service. Verify by the listening ports (7080, 7443) and agent details.

# Evidence

7080 and 7443 listening after the start (2026-07-05)[^evidence]

[^evidence]: Field evidence
