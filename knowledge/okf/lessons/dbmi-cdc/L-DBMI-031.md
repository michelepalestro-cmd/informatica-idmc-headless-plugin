---
type: "IDMC Lesson"
title: "Failed probe jobs linger in Running Jobs until undeployed"
description: "Failed DBMI probe instances stay in Monitor > Running Jobs until they are undeployed (in the UI or with `job/undeploy`); clean them up before demos and before deleting the tasks."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-031"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Failed probe jobs linger in Running Jobs until undeployed

Failed DBMI probe instances stay in Monitor > Running Jobs until they are undeployed (in the UI or with `job/undeploy`); clean them up before demos and before deleting the tasks.

# Evidence

Running Jobs clean after undeploying three probes (2026-09-24)[^evidence]

[^evidence]: Field evidence
