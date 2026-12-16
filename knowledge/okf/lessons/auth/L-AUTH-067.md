---
type: "IDMC Lesson"
title: "In a shared org some UI roles are licence-locked for the demo user"
description: "In a shared presales org the demo user saw \"insufficient permissions\" on Monitor > All Jobs, Data Integration > My Jobs, Monitor > Application Integration and the Application Integration Console, and adding the Monitor…"
tags: ["auth", "wall"]
x-idmc-id: "L-AUTH-067"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In a shared org some UI roles are licence-locked for the demo user

In a shared presales org the demo user saw "insufficient permissions" on Monitor > All Jobs, Data Integration > My Jobs, Monitor > Application Integration and the Application Integration Console, and adding the Monitor or Operator roles failed with "license status is not enabled": the org's licence, not the user's roles, is the limit. Demonstrate with Monitor > Running Jobs, the Operational Insights dashboards and applications that read the job APIs directly.

# Evidence

addRoles licence error and UI permission messages (2026-09-24)[^evidence]

[^evidence]: Field evidence
