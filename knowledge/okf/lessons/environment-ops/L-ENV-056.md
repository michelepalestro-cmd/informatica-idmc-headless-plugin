---
type: "IDMC Lesson"
title: "Grafana provisioning and datasource traps"
description: "File-provisioned dashboards win over UI saves (edit the file; a same-uid DB copy is shadowed; `editable:false` titles change only after a full provider cycle); file-provisioned alert rules reject API updates (PUT 500; e…"
tags: ["environment-ops", "gotcha", "403", "HTTP 500"]
x-idmc-id: "L-ENV-056"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-10"}]
stale_after: "2027-01-08"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Grafana provisioning and datasource traps

File-provisioned dashboards win over UI saves (edit the file; a same-uid DB copy is shadowed; `editable:false` titles change only after a full provider cycle); file-provisioned alert rules reject API updates (PUT 500; edit the rules file and call `POST /api/admin/provisioning/alerting/reload`); the Infinity datasource returns empty results for hosts outside `allowedHosts` or without `parser: "backend"`, and panels missing `url_options` crash in the browser while the API query succeeds; the BigQuery plugin rejects `format: "time_series"` (use `"timeseries"`); behind a sub-path all API calls need the sub-path, and BusyBox `wget` in the container cannot send PUT or DELETE; audit panels in parallel through `POST /api/ds/query`. More traps: the BigQuery datasource health check shows 403 when the Cloud Resource Manager API is disabled in the project, yet real queries work (judge the datasource with `POST /api/ds/query`, not the health button); the provisioning directory is often bind-mounted read-only into the container, so write dashboard JSON to the host-side directory and call `POST /api/admin/provisioning/dashboards/reload`; an e-mail admin login breaks URL-embedded credentials (use `curl -u '<user>@example.com'` and let curl prompt for the password, so it never sits on the command line), and wrong admin credentials fall back silently to the anonymous Viewer (GETs succeed, POST and DELETE answer 'Permissions needed'). Apps that read IDMC-built marts directly: a summary endpoint that ran about 14 sequential COUNT(*) queries took about 10 s on every cold cache; collapse the counts into one query, prime the cache at startup, do not wire page controls inside that call's success handler, and validate LIMIT parameters (a negative value surfaced as HTTP 500).

# Evidence

420 panels audited; provisioning fixes held across provider cycles; a panel query returned 48 rows through /api/ds/query while the health check showed 403, and the provisioning reload from the host path worked (2026-09-10)[^evidence]

[^evidence]: Field evidence
