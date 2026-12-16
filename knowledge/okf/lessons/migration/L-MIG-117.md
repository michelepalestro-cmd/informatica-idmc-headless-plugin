---
type: "IDMC Lesson"
title: "For CAI objects repoInfo.repoHandle is the repository EntryId, not a v2 id"
description: "In `exportMetadata.v2.json` (and the CLI's per-object sidecar JSON) Data Integration and SYS objects carry a 20-character v2 id in `metadata.repoInfo.repoHandle` (for example `<orgId>0B00000000001D` for a connection, `<…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-117"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# For CAI objects repoInfo.repoHandle is the repository EntryId, not a v2 id

In `exportMetadata.v2.json` (and the CLI's per-object sidecar JSON) Data Integration and SYS objects carry a 20-character v2 id in `metadata.repoInfo.repoHandle` (for example `<orgId>0B00000000001D` for a connection, `<orgId>25...` for an AgentGroup), but PROCESS, AI_CONNECTION, AI_SERVICE_CONNECTOR, GUIDE and PROCESS_OBJECT entries carry the CAI EntryId (`<id>-gt-<n>-<timestamp>::pd.xml`, `::conn.xml`, `::po.xml`). Projects have `repoInfo: null`. An id map that treats repoHandle as a v2 id must branch on objectType; for CAI assets map by v3 objectGuid or by path and name. Refines [L-MIG-036](../migration/L-MIG-036.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
