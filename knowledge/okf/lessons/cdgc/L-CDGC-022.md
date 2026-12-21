---
type: "IDMC Lesson"
title: "Create validates the runtime environment; readyToRun=false never blocked scans"
description: "The create call validates the runtime environment named in `globalConfigOptions` Execution."
tags: ["cdgc", "overturned", "500"]
x-idmc-id: "L-CDGC-022"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create validates the runtime environment; readyToRun=false never blocked scans

The create call validates the runtime environment named in `globalConfigOptions` Execution. In June 2026 it returned 500 "Error while validating Runtime Environment detail [<reId>] under global config option [Execution]" while the RE-nested `readyToRun` was false, and restarts or a brand-new RE did not clear it; the same session noted the calls probably lacked `IDS-SESSION-ID`/`X-INFA-ORG-ID`. In September 2026 creates validated once `IDS-SESSION-ID` was sent. `readyToRun=false` never blocked scans of existing sources or mapping-task runs. On a validation failure, re-send with the full header set before touching the RE.

# Evidence

500 on create (2026-06-27); scans ran with readyToRun=false (2026-06-28); creates validated with IDS-SESSION-ID (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-136](../cdgc/L-CDGC-136.md)
