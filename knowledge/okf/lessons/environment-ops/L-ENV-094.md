---
type: "IDMC Lesson"
title: "Grafana's BigQuery plugin 3.x needs Grafana 11.6 or later: pin grafana-bigquery-datasource 2.2.1 on older Grafana"
description: "On Grafana OSS 11.3.1 an unpinned install pulled grafana-bigquery-datasource 3.4.3, whose frontend needs Grafana 11.6 or later: the plugin frontend failed to load in the browser ('react/jsx-runtime' 404) and every BigQu…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-094"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Grafana's BigQuery plugin 3.x needs Grafana 11.6 or later: pin grafana-bigquery-datasource 2.2.1 on older Grafana

On Grafana OSS 11.3.1 an unpinned install pulled grafana-bigquery-datasource 3.4.3, whose frontend needs Grafana 11.6 or later: the plugin frontend failed to load in the browser ('react/jsx-runtime' 404) and every BigQuery panel showed an error, while server-side queries through POST /api/ds/query still worked. Pin the version in the install variable (`GF_INSTALL_PLUGINS="grafana-bigquery-datasource 2.2.1"`), recreate only the Grafana container, and check the version at `/api/plugins/grafana-bigquery-datasource/settings`.

# Evidence

panels broken with 3.4.3 and rendering with 2.2.1 after the pin (2026-10-08); 79 panel queries, 0 errors (2026-10-08)[^evidence]

[^evidence]: Field evidence
