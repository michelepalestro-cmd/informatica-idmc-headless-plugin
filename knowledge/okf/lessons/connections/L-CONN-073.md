---
type: "IDMC Lesson"
title: "Fabric capacity errors: 24801 throttled, 24800 paused, APP_13400 on browse"
description: "Error 24801 'capacity exceeded' (or the connection-test text 'Fabric compute capacity has exceeded its limits') is a capacity throttle; it can be self-inflicted by failing jobs that keep hammering the capacity."
tags: ["connections", "gotcha", "403", "APP_13400"]
x-idmc-id: "L-CONN-073"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-12"}]
stale_after: "2026-11-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fabric capacity errors: 24801 throttled, 24800 paused, APP_13400 on browse

Error 24801 'capacity exceeded' (or the connection-test text 'Fabric compute capacity has exceeded its limits') is a capacity throttle; it can be self-inflicted by failing jobs that keep hammering the capacity. Free fix before any resize: pause every job that hits it, kill orphan loaders holding port 1433 connections, then suspend and resume the capacity (`az fabric capacity suspend|resume -g <rg> --capacity-name <name>`). Error 24800 means the capacity is paused. `GET /api/v2/connection/source/<connId>?type=table` on a Fabric connection returned 403 APP_13400 'compute capacity exceeded' while the credentials were fine. An F2 handled light reads but locked for minutes after one mapping job; sustained loads needed F4. Capacity metrics live in the Fabric Capacity Metrics app, and the admin API is the source of truth for the SKU.

# Evidence

24801 cleared by pausing jobs plus suspend/resume (2026-07-07); 24800 on every run while paused (2026-07-12)[^evidence]

[^evidence]: Field evidence
