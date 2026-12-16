---
type: "IDMC Lesson"
title: "A gateway-only BigQuery connection fails the v2 connection test yet serves 'Query the data': prove it with a data query, not the test"
description: "On a pod where the CDI BigQuery V2 connector accepts the service-account key only as the header-less PEM body, a copy of the working CDI connection whose `privateKey` holds the unmodified PEM (BEGIN/END lines and newlin…"
tags: ["claire-mcp", "gotcha", "APP_105060"]
x-idmc-id: "L-MCP-127"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A gateway-only BigQuery connection fails the v2 connection test yet serves 'Query the data': prove it with a data query, not the test

On a pod where the CDI BigQuery V2 connector accepts the service-account key only as the header-less PEM body, a copy of the working CDI connection whose `privateKey` holds the unmodified PEM (BEGIN/END lines and newlines, the form the Data Gateway opens; [L-CONN-035](../connections/L-CONN-035.md)) fails `GET /api/v2/connection/test/<connId>` with APP_105060 'Failed to create service account credentials. Invalid PKCS#8 data.', and the very next `data_explore` call ran its SQL on that connection: the v2 test exercises the CDI connector's key handling, not the gateway's. Keep one connection per consumer when they disagree (CDI and catalog scans on the header-less copy, whose test passes; the gateway on the PEM copy), write 'gateway-only, the connection test fails by design' in the second one's description so nobody re-keys it to make the test pass, and prove it with one data query plus the gateway log ('Received request to get connection connectionId: <id>' ... 'SQL [...] and Connection ID [<id>]'). The gateway's try order is neither connection id nor creation time: the new connection was tried, and used, before an older connection holding the same working key form, so it can also start serving other catalog sources' prompts on the same project; deleting it sends them on to the next connection whose key opens ([L-MCP-125](../claire-mcp/L-MCP-125.md)).

# Evidence

One connection test (APP_105060 in 1.3 s; the header-less copy passed in 1.7 s) and one data_explore call right after (28 s, correct row count): the gateway log shows two header-less connections failing to open, then the new PEM connection executing the SQL; the older PEM connection was not tried (2026-10-04)[^evidence]

[^evidence]: Field evidence
