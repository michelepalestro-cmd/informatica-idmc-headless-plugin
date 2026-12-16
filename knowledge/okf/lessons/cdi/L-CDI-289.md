---
type: "IDMC Lesson"
title: "Dynamic Mapping Tasks are v3 type BATCH_MAPPING and are read at /batch-mapping/api/v1/dynamictask/<id> on the pod host, without /saas"
description: "A v3 objects query for type DMAPPINGTASK or DMT returns count 0, exactly like an invented type; the Dynamic Mapping Task type is `BATCH_MAPPING`."
tags: ["cdi", "route", "404", "500", "CMN_001"]
x-idmc-id: "L-CDI-289"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Dynamic Mapping Tasks are v3 type BATCH_MAPPING and are read at /batch-mapping/api/v1/dynamictask/<id> on the pod host, without /saas

A v3 objects query for type DMAPPINGTASK or DMT returns count 0, exactly like an invented type; the Dynamic Mapping Task type is `BATCH_MAPPING`. `GET https://<pod>.<domain>.informaticacloud.com/batch-mapping/api/v1/dynamictask/<v3 id>` with the session headers returns 200 with name, description, mappingId, mappingDocType MAPPING, runtimeEnvironmentId, scheduleId, state VALID, `groups[]` {groupName, enabled} and `parameters[]` {uniqueName 'Source:p_src_conn', name, txName, type SOURCE_CONNECTION, scope, ...} plus the jobs. The same path under `/saas` answers 404 (HTML), and an unknown id answers 500 CMN_001. Two DMTs in the org had been created headless by importing a v3 package (audit event BATCH_MAPPING.CREATE), each with one group and four jobs, so creation by package works. The documented `POST /batch-mapping/api/v1/dynamictask` and running through the managed MCP server jobmanagement (`run_dynamic_mapping_task`, `get_dynamic_mapping_task_status`) were listed but not exercised. Sub-jobs log as type MAPPING. Whether each DMT job counts separately against a monthly job cap ([L-IPU-041](../ipu-licensing/L-IPU-041.md)) is untested.

# Evidence

GET 200 on two DMT objects, 404 under /saas, 500 CMN_001 for a bogus id; v3 type census; org audit log entry for the create (2026-11-01)[^evidence]

[^evidence]: Field evidence
