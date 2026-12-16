---
type: "IDMC Lesson"
title: "The Informatica Cloud Hosted Agent has no Tableau V3 adapter, even when its selections list the connector as enabled"
description: "A Tableau V3 connection bound to the hosted runtime fails its test with 403 APP_105060 naming the `tableauv3` adapter, although the hosted runtime's connector selections show Tableau V3 enabled; the adapter is simply no…"
tags: ["connections", "wall", "403", "APP_105060"]
x-idmc-id: "L-CONN-116"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Informatica Cloud Hosted Agent has no Tableau V3 adapter, even when its selections list the connector as enabled

A Tableau V3 connection bound to the hosted runtime fails its test with 403 APP_105060 naming the `tableauv3` adapter, although the hosted runtime's connector selections show Tableau V3 enabled; the adapter is simply not deployed there ([L-CONN-018](../connections/L-CONN-018.md)). Publishing to Tableau from IDMC therefore needs a Secure Agent with the Tableau V3 connector that can reach the Tableau server. Alternative with no agent: have IDMC write the governed result to a warehouse table and let Tableau read it live.

# Evidence

Connection test on the hosted runtime: APP_105060 tableauv3; the same connection type on a Secure Agent published data sources (2026-10-16, 2026-10-19)[^evidence]

[^evidence]: Field evidence
