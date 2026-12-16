---
type: "IDMC Lesson"
title: "Which PEM form the Simba driver accepts is disputed"
description: "The run reports say DBMI took the 'escaped PEM' (literal backslash-n), but the script that created the DBMI-only connection applied a replace that is a byte-for-byte no-op, so the value sent was most likely the unmodifi…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-035"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Which PEM form the Simba driver accepts is disputed

The run reports say DBMI took the 'escaped PEM' (literal backslash-n), but the script that created the DBMI-only connection applied a replace that is a byte-for-byte no-op, so the value sent was most likely the unmodified PEM from the key file (JSON-encoded normally). An earlier finding on another pod said the v2 connection API needed escaped newlines for CDI as well. Treat the exact form as unknown and probe it on each pod.

# Evidence

reports vs the script source (2026-09-28); earlier pod finding (2026-09-22/25)[^evidence]

[^evidence]: Field evidence
