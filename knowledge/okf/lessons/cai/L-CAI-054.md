---
type: "IDMC Lesson"
title: "Model long-running external work as an async process"
description: "For callbacks from slow external work, build the process as accept, dispatch, suspend, resume on the callback (a message event), with a timer to back the timeout."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-054"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Model long-running external work as an async process

For callbacks from slow external work, build the process as accept, dispatch, suspend, resume on the callback (a message event), with a timer to back the timeout. Building and running such processes costs nothing beyond the metered downstream calls.

# Evidence

edge processes modelled on an existing async sample process (2026-07-08)[^evidence]

[^evidence]: Field evidence
