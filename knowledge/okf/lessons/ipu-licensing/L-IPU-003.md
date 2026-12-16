---
type: "IDMC Lesson"
title: "Published consumption rates for the main services (CPDS v39.1, tier 1)"
description: "These are public rates, not prices: Data Integration 0.16 IPU per compute hour for the first 2,000 hours a month, then 0.025; Data Quality 0.38 then 0.152; Advanced (elastic) DI 0.19; SQL ELT (advanced pushdown) 0.048 I…"
tags: ["ipu-licensing", "law", "453"]
x-idmc-id: "L-IPU-003"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Published consumption rates for the main services (CPDS v39.1, tier 1)

These are public rates, not prices: Data Integration 0.16 IPU per compute hour for the first 2,000 hours a month, then 0.025; Data Quality 0.38 then 0.152; Advanced (elastic) DI 0.19; SQL ELT (advanced pushdown) 0.048 IPU per million rows for the first 100M; Application Integration 1.453 IPU per thousand API calls for the first 20K (tiering down to 0.015); API Center 13.33 per million calls; Database Ingestion CDC 6.5 per million rows for the first 15M; bulk database or application ingestion 0.1 per GB for the first 2 TB; file ingestion 0.03 per GB; DGC Scanner 0.32 per compute hour; CLAIRE GPT 50 per thousand queries. Advanced Serverless variants cost more per unit (DI 0.16 -> 0.28). The rate card converts usage to IPUs; what an IPU costs is set in the customer's Order. Re-verify against the current CPDS before quoting. Newer evidence: [L-IPU-063](../ipu-licensing/L-IPU-063.md).

# Evidence

Documented (CPDS v39.1 matrix, rate-card file)[^evidence]

[^evidence]: Field evidence
