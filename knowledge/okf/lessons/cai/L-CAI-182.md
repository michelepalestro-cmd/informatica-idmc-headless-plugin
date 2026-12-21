---
type: "IDMC Lesson"
title: "Publish-list order: connectors, connections, processes, then guides; process objects are not published"
description: "Generate the publish list from the source tree in four passes: `*.AI_SERVICE_CONNECTOR.xml`, then `*.AI_CONNECTION.xml`, then `*.PROCESS.xml`, then `*.GUIDE.xml`, stripping the `src/` prefix and the `.xml` suffix."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-182"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publish-list order: connectors, connections, processes, then guides; process objects are not published

Generate the publish list from the source tree in four passes: `*.AI_SERVICE_CONNECTOR.xml`, then `*.AI_CONNECTION.xml`, then `*.PROCESS.xml`, then `*.GUIDE.xml`, stripping the `src/` prefix and the `.xml` suffix. PROCESS_OBJECT files go in the import package but never in the publish list: they export with `PublicationStatus` unpublished and are used by reference. Within processes, order subprocesses before their callers when they are published in separate calls. Refines [L-CAI-006](../cai/L-CAI-006.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
