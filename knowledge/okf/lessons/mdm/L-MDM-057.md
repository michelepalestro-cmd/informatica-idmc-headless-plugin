---
type: "IDMC Lesson"
title: "MDM meters outside the IPU pool; record-processing cost is unknown until measured"
description: "MDM (and Operational Insights) are metered outside the IPU pool."
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-057"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-03"}]
stale_after: "2027-01-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM meters outside the IPU pool; record-processing cost is unknown until measured

MDM (and Operational Insights) are metered outside the IPU pool. The Customer 360 docs give no per-record IPU rate, and a near-empty org's metering export showed only an API Center baseline line, which is not an MDM rate. Take a metering snapshot before and after an ingest and a match/merge run to get a real unit cost, and do not extrapolate before then.

# Evidence

CPDS v39.1 pp.7, 28 (2026-09-03); metering export review (2026-08-03) [doc][^evidence]

[^evidence]: Field evidence
