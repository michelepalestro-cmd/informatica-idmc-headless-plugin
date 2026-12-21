---
type: "IDMC Lesson"
title: "Split integration by purpose: the API layer runs the application in real time, IDMC owns everything that feeds or serves analytics, and only API-shaped edges go through CAI"
description: "A division that kept roles clear where an API-led platform (an API gateway product such as MuleSoft) and IDMC run side by side."
tags: ["cai", "decision"]
x-idmc-id: "L-CAI-088"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Split integration by purpose: the API layer runs the application in real time, IDMC owns everything that feeds or serves analytics, and only API-shaped edges go through CAI

A division that kept roles clear where an API-led platform (an API gateway product such as MuleSoft) and IDMC run side by side. The API layer owns the doors into the application: every button's API from web, mobile, point-of-sale and staff tools into the operational database, application logic such as payment ledger legs, and the real-time app-to-CRM record sync. IDMC owns everything that feeds or serves analytics: CDC and CDI bring source data natively into the warehouse (raw to gold, DQ, catalog, golden records) and never pass through an app API where a native connector exists; CDI keeps the batch golden sync to the CRM; CAI carries only the analytics integrations that are API- or event-shaped (API-usage events into the warehouse, golden-record activation back into the apps by calling the app's own API). Keep a real-time data-quality check (cleanse + validate + decision) as an IDMC service (a CAI process) that the API layer calls fail-open ([L-CAI-082](../cai/L-CAI-082.md)), so the DQ rules exist once. Never route BI or analytics data through the API layer (it bypasses lineage, governance and DQ), never make an application's critical path wait on a batch job, and let golden data flow back into the app database through one writer. Facts that shaped it: CAI calls are not jobs, so moving work between CAI and the API layer saves no jobs ([L-IPU-044](../ipu-licensing/L-IPU-044.md)); batch jobs count against a monthly job cap; anonymous CAI endpoints in the app path were a security gap ([L-CAI-038](../cai/L-CAI-038.md)). Audit an existing build for crossings (CAI processes in the app's request path, clients that bypass the gateway, gateway logs written straight to the warehouse, two writers of golden data into the app, custom loaders that belong to neither side), record the decision per edge in the architecture inventory, and move edges one at a time with the old path as rollback; before moving a flow, confirm the API platform has runtime capacity (an expired trial with no production capacity blocked one move). Within CAI, use it for HTTP/REST/SOAP edges (outbound SaaS and model APIs, inbound webhooks, admin APIs, managed public APIs), and keep database wire protocols, message buses and outbox relays, WebSockets, media streams, presigned object-storage URLs, SMTP and the hottest server-side paths direct, for latency and because CAI meters per invocation.

# Evidence

Edge-by-edge inventory with code evidence (2026-07-01); an architecture audit of every hop against the split found five crossings (6 CAI processes, one bypassing client and one direct warehouse loader on the wrong side) and gave each a migration item; the real-time CAI leg measured 0.2-2 s against minutes for batch lanes (2026-10-01 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
