---
type: "IDMC Lesson"
title: "Erasure through a CDC pipeline: deletes reach the warehouse, but change history, IDMC-built layers, SaaS copies and logins keep the person"
description: "A delete in the operational database flows through CDC to the warehouse tables (L-DBMI-026), but that is not erasure."
tags: ["dbmi-cdc", "security"]
x-idmc-id: "L-DBMI-051"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Erasure through a CDC pipeline: deletes reach the warehouse, but change history, IDMC-built layers, SaaS copies and logins keep the person

A delete in the operational database flows through CDC to the warehouse tables ([L-DBMI-026](../dbmi-cdc/L-DBMI-026.md)), but that is not erasure. The warehouse change history (`APPENDS()` and time travel, about 7 days) still returns the deleted rows; IDMC-built layers that are not mirrors keep their copies (three minutes after an erase the old email, phone or name still sat in 4 CDC tables, 5 real-time views and 6 curated or activation tables of 36 checked, plus log and outbox tables in the source database); a CRM contact created by a real-time process or a batch upsert keeps name, email and phone; and the identity provider keeps the login. Design erasure as an explicit fan-out with a per-system check: delete or anonymize the CRM record (a minute-level job anonymized one in about 36 s), delete the login, tombstone-and-purge each warehouse layer, keep only a tombstone without personal data, exclude erased keys from every reverse-ETL, activation and SaaS upsert, and document the residual window of warehouse time travel (or shorten the dataset's time-travel window if policy requires).

# Evidence

An erasure test left the login working and the CRM contact intact until two fixes, after which the contact anonymization job completed in 36 s (2026-09-29); an erase inventory by key across 36 warehouse tables (2026-10-03); latency studies read purged test records back from the CDC change history (2026-10-01)[^evidence]

[^evidence]: Field evidence
