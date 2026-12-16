---
type: "IDMC Lesson"
title: "Deferring work for shared load or another session's lease needs a bounded wait and a capped fallback: the user had to push 'make it happen now'"
description: "A read-only evaluation paused itself for more than 20 minutes while another session loaded the shared VM, and IDMC profile runs were not started because that session held the project lease."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-140"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deferring work for shared load or another session's lease needs a bounded wait and a capped fallback: the user had to push 'make it happen now'

A read-only evaluation paused itself for more than 20 minutes while another session loaded the shared VM, and IDMC profile runs were not started because that session held the project lease. The user had to ask for both to happen as soon as possible. When yielding to shared load, state the condition and the maximum wait, then fall back automatically to a capped run (fewer threads, memory limit); read-only job runs in a leased project can usually go ahead with a note on the lease holder's card.

# Evidence

Paused at load 30-44 on 32 cores; restarted with no waits at 4 threads; profiles completed within ~15 minutes (2026-11-02)[^evidence]

[^evidence]: Field evidence
