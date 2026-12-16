---
type: "IDMC Lesson"
title: "After moving to a new org, send one batched vendor case with only what the vendor alone can fix, each item with its evidence"
description: "Collect the post-cutover gaps that no headless or UI step can close and send them as one case, ordered by urgency: (1) the real monthly job limit when the Licenses page shows no jobs row and every limit reads -1 on a tr…"
tags: ["migration", "process", "FRS_082"]
x-idmc-id: "L-MIG-074"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After moving to a new org, send one batched vendor case with only what the vendor alone can fix, each item with its evidence

Collect the post-cutover gaps that no headless or UI step can close and send them as one case, ordered by urgency: (1) the real monthly job limit when the Licenses page shows no jobs row and every limit reads -1 on a trial edition (an earlier org with the same reading stopped at exactly 10,000 jobs, [L-IPU-041](../ipu-licensing/L-IPU-041.md)), plus a request to raise it or move to a non-trial licence; (2) services that restart-loop for lack of a licence or setup (for example the Data Access Management agent and proxy exiting with code 133 after 'Initializing TMS and CMS configuration services', [L-AGENT-091](../agent/L-AGENT-091.md)), with the licence-read evidence; (3) CAI assets stuck with duplicate runtime rows ('singleton sequence ... 2 items') or no runtime entry (AvrEntryNotFoundFault) that block deletes (FRS_082, [L-CAI-078](../cai/L-CAI-078.md)); (4) reproducible product defects with a minimal repro (for example DBMI CDC shifting fractional-second digits, [L-DBMI-024](../dbmi-cdc/L-DBMI-024.md)); (5) the engine and selection-list diff against the old org. Leave out tenant issues of other products (BI OAuth policy, SaaS storage), re-check each item the same day and drop those that resolve before sending, and post the case number where the team tracks work.

# Evidence

One case covered the job limit, the DAM licence, 2 stuck CAI assets, the DBMI defect and the missing services; two earlier items (the data gateway, BigQuery profiling) were removed after they started working[^evidence]

[^evidence]: Field evidence
