---
type: "IDMC Lesson"
title: "Public v2 selections route: /saas/api/v2/runtimeEnvironment/<id>/selections[/details] with icSessionId and a partial PUT body"
description: "Besides the KB's `/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` (`IDS-SESSION-ID`), the v2 plane has `GET /saas/api/v2/runtimeEnvironment/<reId>/selections` (current) and `/selections/details` (every service,…"
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-133"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Public v2 selections route: /saas/api/v2/runtimeEnvironment/<id>/selections[/details] with icSessionId and a partial PUT body

Besides the KB's `/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` (`IDS-SESSION-ID`), the v2 plane has `GET /saas/api/v2/runtimeEnvironment/<reId>/selections` (current) and `/selections/details` (every service, connector and additional service with its id) under `icSessionId`. The CLI PUTs to `/selections` only the items it changes: `{"services":{"selections":[{"id","name","enabled"}]},"connectors":{"selections":[...]},"additionalServices":{"selections":[...]}}`, with ids resolved from `/selections/details`. Expect the same engine rollover as the /ui PUT. Refines [L-AGENT-039](../agent/L-AGENT-039.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
