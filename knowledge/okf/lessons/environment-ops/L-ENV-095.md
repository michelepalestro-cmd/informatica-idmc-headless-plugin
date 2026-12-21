---
type: "IDMC Lesson"
title: "An anonymous Grafana Viewer can send any SQL through /api/ds/query: allow only the dashboards' own queries"
description: "With anonymous Viewer access, `POST /api/ds/query` runs whatever query the caller sends, with no credentials, against every datasource the dashboards use: PII columns, raw payloads, sleep queries and large warehouse sca…"
tags: ["environment-ops", "security", "403"]
x-idmc-id: "L-ENV-095"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An anonymous Grafana Viewer can send any SQL through /api/ds/query: allow only the dashboards' own queries

With anonymous Viewer access, `POST /api/ds/query` runs whatever query the caller sends, with no credentials, against every datasource the dashboards use: PII columns, raw payloads, sleep queries and large warehouse scans billed to the project. A bytes-billed cap per query and a read-only database role with a statement timeout limit the damage, not the exposure. A small guard in front of Grafana closed it: a reverse-proxy route that sends every non-GET request to a service allowing only the exact panel queries of the provisioned dashboards, plus 403 on the datasource proxy, the alert-rule evaluation endpoint and the admin login. Serve the dashboards from views without PII columns as well.

# Evidence

arbitrary SQL answered on the public URL without credentials (2026-10-08); 17 of 17 public guard tests passed (2026-10-08)[^evidence]

[^evidence]: Field evidence
