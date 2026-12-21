---
type: "IDMC Lesson"
title: "Every selections PUT also rolls DIS, Mass Ingestion and Connector_Service to their newest builds"
description: "Any PUT to `.../selections/ui`, even one that only deselects a service, upgrades Data_Integration_Server, MassIngestionRuntime and Connector_Service to the newest build (seen: DIS 77.0.4 -> 77.0.5 -> 77.0.6, Connector_S…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-042"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every selections PUT also rolls DIS, Mass Ingestion and Connector_Service to their newest builds

Any PUT to `.../selections/ui`, even one that only deselects a service, upgrades Data_Integration_Server, MassIngestionRuntime and Connector_Service to the newest build (seen: DIS 77.0.4 -> 77.0.5 -> 77.0.6, Connector_Service 21.0.3 -> 21.0.5, MassIngestionRuntime 30.3 -> 30.5 across three changes). Jobs submitted meanwhile queue for about 5 minutes while the engines redeploy; a running CDC job was unaffected. Batch selection changes and make them between lanes, never right before a timed run or demo.

# Evidence

Three rollovers observed; lanes queued ~5 min after each PUT (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
