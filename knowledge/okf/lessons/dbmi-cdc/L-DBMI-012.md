---
type: "IDMC Lesson"
title: "Four source rules that each failed a DBMI CDC job until fixed"
description: "(1) DBMI creates `public.infa_persistent_<task>_<job>` itself, so the CDC role needs CREATE on schema `public`."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-012"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Four source rules that each failed a DBMI CDC job until fixed

(1) DBMI creates `public.infa_persistent_<task>_<job>` itself, so the CDC role needs CREATE on schema `public`. (2) That table must not be in any publication, so no `FOR ALL TABLES` publication may exist: drop it and list the tables explicitly. (3) Every captured table must be `REPLICA IDENTITY FULL` (deletes on tables without a primary key need it too). (4) Create the slot (`pg_create_logical_replication_slot('<slot>','pgoutput')`) after the publication, because pgoutput decodes with the historic catalog.

# Evidence

each rule failed the job until fixed; the task deployed after the changes (2026-09-24 to 2026-09-26)[^evidence]

[^evidence]: Field evidence
