---
type: "IDMC Lesson"
title: "v2 mapping and connection lists are unpaginated: limit, skip and maxRecordsCount are ignored"
description: "GET <serverUrl>/api/v2/mapping and /api/v2/connection return every record in one response and ignore limit, skip and maxRecordsCount (verified live by the maintainers of an open-source catalog connector)."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-315"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 mapping and connection lists are unpaginated: limit, skip and maxRecordsCount are ignored

GET <serverUrl>/api/v2/mapping and /api/v2/connection return every record in one response and ignore limit, skip and maxRecordsCount (verified live by the maintainers of an open-source catalog connector). Very large orgs (over 10k mappings or 1k connections) can hit request timeouts; raise the timeout or scope by tag through the v3 objects API, which does page with limit/skip. /api/v2/mttask is often restricted to some roles (403).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
