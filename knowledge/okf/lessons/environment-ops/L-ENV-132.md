---
type: "IDMC Lesson"
title: "ActiveMQ Artemis crash-loops with 'Initial heap size set to a larger value than the maximum heap size' when you cap only -Xmx"
description: "The Artemis image starts the JVM with a default -Xms512M."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-132"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ActiveMQ Artemis crash-loops with 'Initial heap size set to a larger value than the maximum heap size' when you cap only -Xmx

The Artemis image starts the JVM with a default -Xms512M. Setting only a lower -Xmx (for example 384M) to fit a shared agent host makes the broker exit at once and the container restart forever with 'Error occurred during initialization of VM: Initial heap size set to a larger value than the maximum heap size'. Set both values in JAVA_ARGS (for example `-Xms128M -Xmx384M`), recreate the container and wait for the broker's started log line before creating queues.

# Evidence

container 'Restarting (1)' 25 s after start; logs showed -Xms512M -Xmx384M; fixed to -Xms128M -Xmx384M, broker started, 3 ANYCAST queues created (2026-10-08)[^evidence]

[^evidence]: Field evidence
