---
type: "IDMC Lesson"
title: "CAI has never run in the org, and publish and run are UI-only (/active-bpel/rt 404, /process-engine/rt 401)"
description: "Concluded from probes on the wrong host and from an empty run-history table on the agent."
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-110"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-042.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI has never run in the org, and publish and run are UI-only (/active-bpel/rt 404, /process-engine/rt 401)

Concluded from probes on the wrong host and from an empty run-history table on the agent. Cloud-published processes run on `<pod>-cai`, where dozens were deployed and invocable. Was believed to 2026-07-07; overturned by [L-CAI-042](../cai/L-CAI-042.md).

# Evidence

404/401 probes and an empty agent-side table (to 2026-07-07)[^evidence]

[^evidence]: Field evidence
