---
type: "IDMC Lesson"
title: "Estimator traps: a service name that does not match the rate card prices at 0 with no error"
description: "Estimators that look up the service string on the rate card (for example an Excel MATCH) silently price a line at 0 when the name differs: the rate card abbreviates the CDC lines ('App Ingestion and Replication - Change…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-010"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Estimator traps: a service name that does not match the rate card prices at 0 with no error

Estimators that look up the service string on the rate card (for example an Excel MATCH) silently price a line at 0 when the name differs: the rate card abbreviates the CDC lines ('App Ingestion and Replication - Change Data Capture', 'DB Ingestion...') while the Measurement Guide uses full names. Keep separate constants for the rate-card name and the metering name, and recalculate in Excel to catch zeros.

# Evidence

A CDC line priced at 0 (2026-08-03)[^evidence]

[^evidence]: Field evidence
