---
type: "IDMC Lesson"
title: "Cost run-rate without a billing export: a temporary 32-vCPU scale-up, stopped VMs' disks and an unmanaged backup bucket were the big items"
description: "Asked what the cloud costs per month, there was no billing export and no API that returns spend without one, so the estimate came from an inventory of resources times the public on-demand rates."
tags: ["environment-ops", "perf"]
x-idmc-id: "L-ENV-124"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cost run-rate without a billing export: a temporary 32-vCPU scale-up, stopped VMs' disks and an unmanaged backup bucket were the big items

Asked what the cloud costs per month, there was no billing export and no API that returns spend without one, so the estimate came from an inventory of resources times the public on-demand rates. The largest items were a 'temporary' scale-up of the migration VM (the biggest line, still in place days later), disks and a machine image of a stopped restore VM, 62 snapshots (5 TB) and a backup bucket with no lifecycle that grew every day. Before scaling back, measure the real need: the database used 69 GB of an 80 GB container cap, so the planned 64 GB machine would not fit and the safe step down was 128 GB. Turn on the billing export to BigQuery on day one, put an end date on every temporary scale-up, and set lifecycle rules on backup buckets.

# Evidence

Estimated run-rate about $3,050/month (range 2,900-3,200); host CPU averaged 71 % (p90 98 %) during a full IDMC backfill (2026-11-02)[^evidence]

[^evidence]: Field evidence
