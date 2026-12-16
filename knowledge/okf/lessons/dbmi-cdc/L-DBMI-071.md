---
type: "IDMC Lesson"
title: "Streaming ingestion (SIS) REST on the -ing host: sisvc CreateEntity/CopyEntities, OData.SI.Deploy/Start/Stop/Undeploy, monitor and MIJobs"
description: "On `https://<pod>-ing.<domain>.informaticacloud.com` with IDS-SESSION-ID."
tags: ["dbmi-cdc", "route"]
x-idmc-id: "L-DBMI-071"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Streaming ingestion (SIS) REST on the -ing host: sisvc CreateEntity/CopyEntities, OData.SI.Deploy/Start/Stop/Undeploy, monitor and MIJobs

On `https://<pod>-ing.<domain>.informaticacloud.com` with IDS-SESSION-ID. Create: `POST /sisvc/restapi/v1/CreateEntity/Documents`; update: `POST /sisvc/restapi/v1/UpdateEntity/Documents`; copy: `POST /sisvc/restapi/v1/CopyEntities` {targetLocationID, sourceEntities:[{sourceId, targetName, targetDescription}]}. Lifecycle (no body): `POST /sisvc/api/v1/Dataflows('<dataflowId>')/OData.SI.Deploy` (also .Undeploy, .Start, .Stop; deploy outcome via OData.SI.DeploymentResult). Monitor: `GET /sisvc/monitor/v1/status/dataflows/<id>`, `/statistics/dataflows/<id>`, `/history/dataflows/<id>`, `/jobs/<dataflowId>/<runId>` (runId changes on every deployment). List jobs: `GET /mijobmonitor/api/v1/MIJobs?$count=true&$filter=(startedBy eq '<user>')&$orderby=deployTime desc&$skip=0&$top=25` (filter on assetName, assetType, startedBy, status).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
