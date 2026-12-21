---
type: "IDMC Lesson"
title: "IDMC source-control REST is v3 and asynchronous: POST checkin, checkout or pull, then poll sourceControlAction"
description: "Endpoints under `/public/core/v3/`: POST `checkout`, `undoCheckout`, `checkin` (`objects[{id, includeContainerAssets}]` plus a required `summary` of at most 255 characters), `pull` (`commitHash`, `objects[{id|path,type}…"
tags: ["migration", "route"]
x-idmc-id: "L-MIG-097"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDMC source-control REST is v3 and asynchronous: POST checkin, checkout or pull, then poll sourceControlAction

Endpoints under `/public/core/v3/`: POST `checkout`, `undoCheckout`, `checkin` (`objects[{id, includeContainerAssets}]` plus a required `summary` of at most 255 characters), `pull` (`commitHash`, `objects[{id|path,type}]`, and `objectSpecification` to remap connections and runtime environments) and `pullByCommitHash`; GET `commit`, `commitHistory?q=path=='<project>/<folder>/<asset>' and type=='DTEMPLATE'`, `compare` and `repositoryConnection?projectIds=`. Each POST returns `{"Id":...,"status":{"state":"NOT_STARTED"}}`; poll `GET /public/core/v3/sourceControlAction/<id>?expand=objects` until SUCCESSFUL, FAILED or WARNING. Check-in types include DTEMPLATE, MTT, DSS, DMAPPLET, MAPPLET, WORKFLOW, TASKFLOW, MI_TASK, UDF, PCS, FWCONFIG and the CAI types PROCESS, AI_CONNECTION, AI_SERVICE_CONNECTOR, GUIDE, PROCESS_OBJECT, HUMAN_TASK. Connections, runtime environments, schedules and Database Ingestion assets cannot be source-controlled, so they must already exist in a target org before a pull. The vendor's asset-management CLI has no Git commands. URL-encode the `q=` filter (quotes and spaces) when building these queries in code. Reported elsewhere (not probed here): compare as a POST with the object id in the path, [L-MIG-110](../migration/L-MIG-110.md); and a second client confirms the flat routes, [L-MIG-109](../migration/L-MIG-109.md).

# Evidence

Vendor platform v3 REST reference, source-control pages (Jul 2026), read 2026-10-02; the CLI binary's strings show only login/logout/lookup/objects/export/import[^evidence]

[^evidence]: Field evidence
