---
type: "IDMC Lesson"
title: "Call a logger as a Service step, not a Subprocess, so its tracing level survives the parent's publish"
description: "A framework author reports that a subprocess's tracing level is reset by the cascading publish of the parent process, so a logger called as a Subprocess becomes verbose again whenever an integration process that uses it…"
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-206"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Call a logger as a Service step, not a Subprocess, so its tracing level survives the parent's publish

A framework author reports that a subprocess's tracing level is reset by the cascading publish of the parent process, so a logger called as a Subprocess becomes verbose again whenever an integration process that uses it is republished. Calling the published logger through a Service step (serviceName = the process API name) keeps its own deployment `tracingLevel="none"`, so log writes add no process-engine persistence. Pair it with a job-tracking table keyed by a process execution context (jobId from util:generateUUID(), mainProcessId and parentProcessId from util:getProcessId()) passed to every child.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
