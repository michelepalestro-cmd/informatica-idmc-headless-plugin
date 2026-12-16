---
type: "IDMC Lesson"
title: "CDI-PC domain API: status, reconcile and delete under /public/api/v1/domains/<ldoId> on the Domain Management Service"
description: "For CDI-PC (PowerCenter domains registered to IDMC), prefix each path with the pod's Domain Management Service base and send `IDS-SESSION-ID`."
tags: ["migration", "route"]
x-idmc-id: "L-MIG-127"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDI-PC domain API: status, reconcile and delete under /public/api/v1/domains/<ldoId> on the Domain Management Service

For CDI-PC (PowerCenter domains registered to IDMC), prefix each path with the pod's Domain Management Service base and send `IDS-SESSION-ID`. `GET /public/api/v1/domains/<ldoId>` returns booleans isRegistered, isOnline, isObsolete. `PATCH /public/api/v1/domains/<ldoId>/reconcile` takes {domainAuthInfo:{username, password, namespace}} (the PowerCenter domain login) and answers 200; `PATCH /public/api/v1/domains/<ldoId>/delete` answers 204. ldoId is the Logical Domain Object id. Register/deregister exist too but the bundled doc gives no path; keep the domain password out of scripts and argv (read it from a secret store).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
