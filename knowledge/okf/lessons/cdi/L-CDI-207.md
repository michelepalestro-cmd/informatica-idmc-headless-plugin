---
type: "IDMC Lesson"
title: "PostgreSQL targets in generated mappings: an Upsert that applied nothing, keep-when-null, uuid reads, and mirror versus history deletes"
description: "In an IMF-generated mapping that fans out to several PostgreSQL reverse-ETL targets, the targets set to operation Upsert behaved as update-only: on a scratch copy where every key was new the session requested 736 rows a…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-207"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL targets in generated mappings: an Upsert that applied nothing, keep-when-null, uuid reads, and mirror versus history deletes

In an IMF-generated mapping that fans out to several PostgreSQL reverse-ETL targets, the targets set to operation Upsert behaved as update-only: on a scratch copy where every key was new the session requested 736 rows and applied 0, with no error, because the generator had not written the writer attributes the UI sets for that operation (the exact attribute was not isolated). Two fixes worked: (a) a Joiner against the target's keys (outer, so unmatched source rows survive), then a Router into an Update target instance (key found) and an Insert target instance (key not found); (b) a later generator that writes those attributes, with which Upsert, Update, Delete and Data Driven all ran on PostgreSQL and BigQuery targets. The template-task Upsert with `targetUpdateColumns` ([L-CDI-089](../cdi/L-CDI-089.md)) was not affected; test new-key inserts on every Upsert target of a generated mapping before it goes live. Other rules from the same swaps: an old per-column update never overwrote a stored value with NULL, so the consolidated mapping needs a keep-when-null Expression (take the stored value when the incoming one is NULL) or stored values get blanked; read PostgreSQL uuid columns as `::text` in the source query; for mirror targets (a database or a JDBC warehouse) do upsert plus a key-sync delete (a master-outer Joiner of target keys to source keys, a Filter where the source key is null, then Delete), never a TRUNCATE ([L-CDI-208](../cdi/L-CDI-208.md)); for append-history targets use insert + update only ([L-CDI-199](../cdi/L-CDI-199.md)).

# Evidence

736 requested / 0 applied on the first build; the Joiner + Router build wrote 753 updates + 5 inserts, 780 + 5 and 780 + 5 on three targets with 0 mismatched keys; a mirror with a delete group did Insert 7 / Update 764 / Delete 2; keep-when-null verified on 51 rows; a mirror equal to the source on 12 of 12 tables (2026-09-29/30)[^evidence]

[^evidence]: Field evidence
