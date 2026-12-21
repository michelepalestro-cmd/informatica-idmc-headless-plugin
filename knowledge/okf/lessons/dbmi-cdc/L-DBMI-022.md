---
type: "IDMC Lesson"
title: "Split a running CDC task onto new slots; drop the old slot only after the old job is gone"
description: "Create the new publications (`FOR TABLE` per split; add `REPLICA IDENTITY FULL` and SELECT for any newly captured table) and their slots; create and deploy the new tasks without starting them; stop the old job and start…"
tags: ["dbmi-cdc", "process"]
x-idmc-id: "L-DBMI-022"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Split a running CDC task onto new slots; drop the old slot only after the old job is gone

Create the new publications (`FOR TABLE` per split; add `REPLICA IDENTITY FULL` and SELECT for any newly captured table) and their slots; create and deploy the new tasks without starting them; stop the old job and start the new ones; watch lag and errors; then undeploy the old job and drop its slot. Dropping the old slot ends the rollback path onto it, so do it only after the new tasks are verified.

# Evidence

split executed 2026-09-29: new tasks live at 03:11Z, old slot dropped at 03:31Z[^evidence]

[^evidence]: Field evidence
