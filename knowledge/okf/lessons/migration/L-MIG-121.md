---
type: "IDMC Lesson"
title: "Redeploy with a package that leaves out the Connections folder so target connection settings survive"
description: "Keep two package lists per project: `all_designs` (project-level, used once for the first install) and `all_exclude_connections` (every folder except Connections and SYS, used for every later deployment)."
tags: ["migration", "pattern"]
x-idmc-id: "L-MIG-121"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Redeploy with a package that leaves out the Connections folder so target connection settings survive

Keep two package lists per project: `all_designs` (project-level, used once for the first install) and `all_exclude_connections` (every folder except Connections and SYS, used for every later deployment). Excluding the connection objects means an OVERWRITE import cannot reset the agent binding, endpoint or secrets that were set by hand in the target after the first install. Distributions follow the same split (`<Bundle>_InitialInstall_All_Designs.zip`, `<Bundle>_Update_Excluding_Connections.zip`). Dependencies outside the package (shared connections, other projects) must be imported first. Refines [L-MIG-011](../migration/L-MIG-011.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
