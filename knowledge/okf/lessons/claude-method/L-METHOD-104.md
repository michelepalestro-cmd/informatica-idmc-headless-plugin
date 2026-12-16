---
type: "IDMC Lesson"
title: "QA suites: deterministic, hermetic and never weakened"
description: "Tests create their own data and delete it at teardown, with the cleanup lane proving residue=0 on every surface the suite writes (app database, identity provider, warehouse after a full resync, object store, mail catche…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-104"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# QA suites: deterministic, hermetic and never weakened

Tests create their own data and delete it at teardown, with the cleanup lane proving residue=0 on every surface the suite writes (app database, identity provider, warehouse after a full resync, object store, mail catcher). Accept "passes every time" only after three consecutive clean full runs with root causes of nondeterminism removed first. Fix the application, never widen an assertion to pass; separate harness bugs from product-behaviour deltas and route the latter to a product decision; a run-everything button is aggregation of existing runners, not new tests; gate test fixtures out of transforms; promote critical watched behaviour into assertions; put a fail-closed guard in front of any test that can hit production (unknown environment = production, live payment keys refused, dry run by default); prove backup and restore before any destructive pass. For an IDMC-backed application, create test identities in a run-specific namespace (for example `qa.<run>.<n>@example.com`) and drive the real public endpoints on every channel. Before cleaning up, run a read-only trace for the namespace that prints, per source row, the event time, the CDC landing lag (APPENDS), the IDMC landing task and time, the golden-table appearance, the CRM record id and the BI publish time, so every hop is proven per record (one story: 18 of 18 rows reached CDC at a median 33.5 s and the landing tables, 11 of 11 the curated tables). Then purge net-zero on every surface with a script that refuses any pattern outside the namespace and dry-runs by default: application tables in foreign-key order, the identity provider, the mail catcher, the CRM (contacts and children by external id, then empty the recycle bin), while source deletes flow through CDC ([L-DBMI-026](../dbmi-cdc/L-DBMI-026.md)). Budget IDMC jobs per story and read the job budget before and after ([L-IPU-058](../ipu-licensing/L-IPU-058.md)).

# Evidence

Three consecutive clean runs with residue=0 verified; story suites over three channels with per-record traces and net-zero purges (2026-09-29 to 2026-10-01)[^evidence]

[^evidence]: Field evidence
