---
type: "IDMC Lesson"
title: "Jobs, connections and runtime environments live on v2; v3 adds objects, users, licences and logs"
description: "The v2 plane (`<serverUrl>/api/v2/*`) carries job, activityLog, activityMonitor, mttask, workflow, schedule, connection, agent, runtimeEnvironment and org."
tags: ["auth", "route", "404"]
x-idmc-id: "L-AUTH-013"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Jobs, connections and runtime environments live on v2; v3 adds objects, users, licences and logs

The v2 plane (`<serverUrl>/api/v2/*`) carries job, activityLog, activityMonitor, mttask, workflow, schedule, connection, agent, runtimeEnvironment and org. The v3 plane (`/saas/public/core/v3/*`) carries objects, lookup, export and import, TagObjects, users, userGroups, roles, privileges, license, securityLog, and read-only activityLog and schedule lists. `GET /public/core/v3/jobs`, `/public/core/v3/connections` and `/public/core/v3/licenses` returned 404 on the org probed (`/public/core/v3/runtimeEnvironments` 404 there and 200 on another pod); `POST /api/v2/alerts` returned 200.

# Evidence

200/404 live (2026-07-25)[^evidence]

[^evidence]: Field evidence
