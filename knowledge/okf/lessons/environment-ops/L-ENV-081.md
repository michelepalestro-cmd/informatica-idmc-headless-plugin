---
type: "IDMC Lesson"
title: "Serve BI dashboards on IDMC outputs without any warehouse login in the BI tool: refill the embedded extracts with a service account and republish"
description: "Three ways to serve warehouse tables that IDMC CDC and CDI keep current, measured on a dashboard of about 35 datasources: (1) live connections: no copy, but every view open runs one serial connection check per datasourc…"
tags: ["environment-ops", "workaround", "HTTP 201", "HTTP 400"]
x-idmc-id: "L-ENV-081"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Serve BI dashboards on IDMC outputs without any warehouse login in the BI tool: refill the embedded extracts with a service account and republish

Three ways to serve warehouse tables that IDMC CDC and CDI keep current, measured on a dashboard of about 35 datasources: (1) live connections: no copy, but every view open runs one serial connection check per datasource ([L-ENV-062](../environment-ops/L-ENV-062.md)), an open view never re-queries by itself, and every view fails when the shared OAuth credential expires ([L-ENV-064](../environment-ops/L-ENV-064.md)); (2) an extract copy refreshed over REST when new data lands ([L-ENV-084](../environment-ops/L-ENV-084.md)): opens in about 8 s and survives a credential cut, but each refresh costs about 3 minutes of the site's metered backgrounder time and still needs a working warehouse credential; (3) a host-built extract push that needs no BI-side warehouse credential at all. Recipe for (3): download the workbook with `includeExtract=true` (each datasource is one custom-SQL relation plus an embedded `.hyper` extract); on a host that holds a read-only warehouse service account run each datasource's own SQL (37 queries in parallel took about 21 s and about 3.6 GB billed); with the Tableau Hyper API delete and re-insert the rows of the existing `Extract.Extract` tables (Hyper column names equal the warehouse result column names; about 1 s) and bump the extract's update time; publish the `.twbx` with overwrite and no connection credentials over a connected app (HTTP 201, about 18-24 s). REST publish must be `multipart/mixed`; a form-data upload returns 406000. Keep the same workbook name and project so its id, contentUrl and every embed survive, back up the production workbook before the first push, serialize publishes per site (concurrent publishes 503, [L-ENV-063](../environment-ops/L-ENV-063.md)), cap publishes per workbook (for example 90 an hour), push only on change ([L-ENV-082](../environment-ops/L-ENV-082.md)) and swap new revisions into open embedded pages ([L-ENV-083](../environment-ops/L-ENV-083.md)). Measured change in the warehouse to visible: about 27-31 s average (11 s fastest) for a small workbook and 67-84 s (40-51 s fastest) for the 35-datasource dashboard; add about 20 s of CDC before the warehouse sees a source change. At the same moment views still bound to the expired OAuth credential returned HTTP 400 while the pushed workbooks returned 200. If you stay on OAuth, republish workbooks after the credential is re-added to re-bind them.

# Evidence

Bogus-twin probes of the credential switch (2026-09-30); push service in production on three workbooks from 2026-10-01: 74 pushes with 0 failures in the first hour, later n=77 at 67 s average / 40 s fastest on the large dashboard and 31 s / 11 s on a small one; REST render check the same day: pushed views 200, OAuth-bound views 400; extract refresh about 3 min of backgrounder time per run (2026-09-30 to 2026-10-02)[^evidence]

[^evidence]: Field evidence
