---
type: "IDMC Lesson"
title: "A remote-exec helper that retries on missing output re-runs non-idempotent commands; background jobs must be detached"
description: "A helper that runs a command over a tunnel and retries up to three times when it sees no result marker re-ran a whole command that had started a publish build, so the build ran twice."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-112"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A remote-exec helper that retries on missing output re-runs non-idempotent commands; background jobs must be detached

A helper that runs a command over a tunnel and retries up to three times when it sees no result marker re-ran a whole command that had started a publish build, so the build ran twice. For anything that is not idempotent: call with a single attempt, start long jobs with `setsid nohup ... < /dev/null &` so they never hold the helper's pipe, and read their log in a separate call.

# Evidence

a duplicate build started 11 s after the first; killed before its publish step[^evidence]

[^evidence]: Field evidence
