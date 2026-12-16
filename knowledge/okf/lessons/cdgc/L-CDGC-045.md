---
type: "IDMC Lesson"
title: "Turn the agent's Metadata services on only for the scan window, and scan one source at a time"
description: "On-agent scans run in `Metadata_Foundation_Agent` and `Metadata_Platform_Service` (with DIS and Connector_Service), which cost several GB of RAM and a lot of CPU on a small host."
tags: ["cdgc", "process"]
x-idmc-id: "L-CDGC-045"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Turn the agent's Metadata services on only for the scan window, and scan one source at a time

On-agent scans run in `Metadata_Foundation_Agent` and `Metadata_Platform_Service` (with DIS and Connector_Service), which cost several GB of RAM and a lot of CPU on a small host. Select them on the runtime environment just before the scan window (`PUT .../runtime/api/v2/runtimeEnvironment/<reId>/selections/ui`; each PUT can roll engines to newer versions and queue work for about 5 minutes), scan sources one after another (profiling only where needed), then deselect them.

# Evidence

Deselecting after the window: MemAvailable 10.1 -> 13.8 GB and CPU pressure 16-19% -> ~10% on a 32 GB host[^evidence]

[^evidence]: Field evidence
