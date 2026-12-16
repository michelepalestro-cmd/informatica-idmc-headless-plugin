---
type: "IDMC Lesson"
title: "Stop and start a listener event source with restadmin eventconnection: it needs IDS-SESSION-ID"
description: "`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/local/restadmin/eventconnection/stop?agentName=<agent>` with `{\"eventRoute\":[\"project:/rt.connection/<conn>/$public/<conn>:<eventSource>\"]}`, and `.../ev…"
tags: ["cai", "route", "HTTP 500"]
x-idmc-id: "L-CAI-122"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stop and start a listener event source with restadmin eventconnection: it needs IDS-SESSION-ID

`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/local/restadmin/eventconnection/stop?agentName=<agent>` with `{"eventRoute":["project:/rt.connection/<conn>/$public/<conn>:<eventSource>"]}`, and `.../eventconnection/start?agentName=<agent>` with `{"routeInfo":[{"eventRoute":"project:/rt.connection/<conn>/$public/<conn>:<eventSource>"}]}`, answer 200 with `eventRouteStatus` IN_ACTIVE or ACTIVE in about 1 s when the header is `IDS-SESSION-ID`. With `INFA-SESSION-ID` every body shape answered HTTP 500 'NullPointerException: Cannot read the array length because "<local4>" is null'. A stopped Kafka event source leaves its consumer group EMPTY (no members) while lag grows; start resumes from the committed offset ([L-CAI-121](../cai/L-CAI-121.md)). This is how a windowed subscriber runs: stop at the end of its window, start at the beginning. Refines the documented route in [L-CAI-046](../cai/L-CAI-046.md).

# Evidence

stop, 3 records waited (lag 3), start, all 3 processed within 1 s of the start, no duplicates; INFA-SESSION-ID answered 500 on the same calls (2026-10-08)[^evidence]

[^evidence]: Field evidence
