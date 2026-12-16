---
type: "IDMC Lesson"
title: "Sub-org licence allocation is UI-only"
description: "Licences are allocated down to a sub-org in the parent org: Administrator > Sub-Organizations > Licenses."
tags: ["ipu-licensing", "wall"]
x-idmc-id: "L-IPU-035"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sub-org licence allocation is UI-only

Licences are allocated down to a sub-org in the parent org: Administrator > Sub-Organizations > Licenses. No REST verb was found here and no receipt text has been captured. Third-party code later reported a full-overwrite `PUT /public/core/v3/license/org/<subOrgId>` from the parent ([L-IPU-072](../ipu-licensing/L-IPU-072.md)), not yet probed here: until it is, the UI path is the proven one.

# Evidence

UI-only walls list (2026-07-26)[^evidence]

[^evidence]: Field evidence
