---
type: "IDMC Lesson"
title: "The CAI-native design routes do not author anything: use an import package"
description: "`POST /active-bpel/asset/v1/processes` returns 500 on any body; `asset/v1/import`, `/deploy` and `/save` returned 500, `designtime/v1/processes` 403 and `services/deploy` 404; `POST /public/core/v3/objects` is 405 (the…"
tags: ["cai", "wall", "403", "405", "500"]
x-idmc-id: "L-CAI-025"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CAI-native design routes do not author anything: use an import package

`POST /active-bpel/asset/v1/processes` returns 500 on any body; `asset/v1/import`, `/deploy` and `/save` returned 500, `designtime/v1/processes` 403 and `services/deploy` 404; `POST /public/core/v3/objects` is 405 (the catalog is read-only). None of them creates a process, connector or connection. The headless authoring path is a v3 import package (clone or from scratch) followed by `asset/v1/publish`. File listeners and human tasks were only ever authored in the designer; Kafka and AMQP event sources, event-bound processes and fault handling are authored by package ([L-CAI-116](../cai/L-CAI-116.md)).

# Evidence

500/403/404 probes (2026-07-25 and 2026-09-22)[^evidence]

[^evidence]: Field evidence
