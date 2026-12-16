---
type: "IDMC Lesson"
title: "Migrate CAI between orgs: publish in order, verify on the target runtime, then switch callers"
description: "The v3 import publishes nothing, so after it publish in the target in dependency order (connectors, app connections, processes without references, processes with references)."
tags: ["cai", "process"]
x-idmc-id: "L-CAI-087"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Migrate CAI between orgs: publish in order, verify on the target runtime, then switch callers

The v3 import publishes nothing, so after it publish in the target in dependency order (connectors, app connections, processes without references, processes with references). Verify against the target's public runtime base with side-effect-free cases plus one real SaaS read-back that proves the app connection's credentials, and only then switch callers in a separate step (base-URL environment variables plus a container recreate). Keep the old org's processes published until the switch is verified.

# Evidence

wave 1 9/9 SUCCESS, 15/15 and 4/4 verification cases, callers switched 11 minutes later (2026-09-28)[^evidence]

[^evidence]: Field evidence
