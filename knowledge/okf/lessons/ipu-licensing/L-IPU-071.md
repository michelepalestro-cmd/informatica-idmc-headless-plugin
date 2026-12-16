---
type: "IDMC Lesson"
title: "Global meter IDs for single-meter ASSET or job-level metering exports"
description: "Asset and job-level metering exports take an optional meterId (omit = all meters); the ids are global vendor constants, not org ids."
tags: ["ipu-licensing", "fact"]
x-idmc-id: "L-IPU-071"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Global meter IDs for single-meter ASSET or job-level metering exports

Asset and job-level metering exports take an optional meterId (omit = all meters); the ids are global vendor constants, not org ids. Examples from the vendor table: Data Integration a2nB20h1o0lc7k3P9xtWS8; Data Integration with Advanced Serverless 35m9fB23Tykj4Fb3rN5q2J; Advanced Data Integration 3TaYTMo6BFYeNIABfVmH0n; Advanced Pushdown Optimization dMN0VeTW4cThHyPovp4GEX; Data Integration - CDC 0sDTANKFZBSbqjzKaXKlmB; Data Quality cPnPIT3XYAziLqIoXtd0KC; Mass Ingestion Database aluxJ8jOKmzdXwD0JuHRS1 (CDC) / 24WXkCWzeSHjFlQvLPDegF; Mass Ingestion Files lCwc4CfL7EEhv9773egFC8; Mass Ingestion Streaming hr7GsCwFFmyfvfZQFn8v81 (job only); Application Integration classic 3uIRkIV5Rt9lBbAPzeR5Kj (job only). Some meters are asset-only (Data Quality, Data Masking, Data Loader), so a job-level request on them returns nothing.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
