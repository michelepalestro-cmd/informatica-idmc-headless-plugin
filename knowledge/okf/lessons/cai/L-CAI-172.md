---
type: "IDMC Lesson"
title: "Re-run a FAILED taskflow through /active-bpel/rt/<apiName>: try the name, then the -1/-2/-3 suffixes, and stop on auth errors"
description: "`POST https://<pod>.<domain>.informaticacloud.com/active-bpel/rt/<apiName>` starts a new run and returns `{\"RunId\": \"<19-digit id>\"}`."
tags: ["cai", "recipe", "403"]
x-idmc-id: "L-CAI-172"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Re-run a FAILED taskflow through /active-bpel/rt/<apiName>: try the name, then the -1/-2/-3 suffixes, and stop on auth errors

`POST https://<pod>.<domain>.informaticacloud.com/active-bpel/rt/<apiName>` starts a new run and returns `{"RunId": "<19-digit id>"}`. The api name is usually the taskflow name (the `assetName` from tf/status), but republished copies are named `<name>-1`, `<name>-2`. Try the exact name, then the suffixes, and stop at the first 2xx: a wrong name starts nothing, so a retry cannot double-run. Re-raise immediately on 401/403 or 'not authorized', or an expired token or a missing Allowed Users/Groups entry is misreported as 'no such taskflow'. Heal logic: RUNNING means no action, SUSPENDED means resume, FAILED means a new run. Refines [L-CAI-031](../cai/L-CAI-031.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
