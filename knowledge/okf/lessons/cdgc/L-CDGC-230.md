---
type: "IDMC Lesson"
title: "Catalog scan times on one 2 vCPU / 16 GB Secure Agent, one job at a time: plan about an hour for a full lineage chain"
description: "Measured, one job at a time on one 2 vCPU / 16 GB Linux Secure Agent."
tags: ["cdgc", "perf", "493", "542"]
x-idmc-id: "L-CDGC-230"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog scan times on one 2 vCPU / 16 GB Secure Agent, one job at a time: plan about an hour for a full lineage chain

Measured, one job at a time on one 2 vCPU / 16 GB Linux Secure Agent. IICS source (Metadata Extraction + Lineage Discovery, one project): 1,295-1,542 s. Lineage Discovery sits STARTING until Metadata Extraction and its Merge Operation and Connection Assignment tasks finish (about 16-18 min), then takes 3-5 min, including Candidate Selection, Recommendations Generation and Auto Accept. Snowflake Metadata Extraction (one schema filter): 768 s, PARTIAL_COMPLETED ([L-CDGC-168](../cdgc/L-CDGC-168.md)). SharePoint Online: 493 s, including File Deprecation Analysis. Azure Blob Storage (one container): about 4-5 min. Tableau (a few workbooks, through a tunnel): 819 s. The catalog Data Quality capability takes about 15 min and locks its source meanwhile. A Tableau scan stuck in Test Connection ran into a 3,600 s client timeout. Rescanning storage, IICS, warehouse and BI in that order took about an hour. Run them in sequence, because overlapping jobs share the agent and catalog locks ([L-CDGC-045](../cdgc/L-CDGC-045.md), [L-CDGC-210](../cdgc/L-CDGC-210.md)).

# Evidence

Job timings from scan logs of 9 catalog jobs across 5 source types (2026-10-26)[^evidence]

[^evidence]: Field evidence
