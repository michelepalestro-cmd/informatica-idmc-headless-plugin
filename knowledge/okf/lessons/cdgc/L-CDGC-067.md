---
type: "IDMC Lesson"
title: "DAM policy authoring has no REST plane on the probed orgs; demonstrate the controls as pushdown"
description: "Data Access Management can be entitled and running (`feature.cdam.*` flags, `Data_Access_Management_Agent` engine RUNNING) while its policy API (`cdam-policy-api`, about 40 `/data360/dam/v1/policies` variants) 404s on e…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-067"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DAM policy authoring has no REST plane on the probed orgs; demonstrate the controls as pushdown

Data Access Management can be entitled and running (`feature.cdam.*` flags, `Data_Access_Management_Agent` engine RUNNING) while its policy API (`cdam-policy-api`, about 40 `/data360/dam/v1/policies` variants) 404s on every verb, `<pod>-dam` has no DNS and the DAM policy census is 0. Build the first policy in the UI. The verdict is org-scoped: a third-party tool fleet ships policy tools, so ask which path they call before calling it a platform wall. Meanwhile the three control types (access control, row filter, de-identification) can be demonstrated as warehouse views or table functions that compute the same result.

# Evidence

404 on about 40 variants with the engine RUNNING; pushdown views returned the expected masked, filtered and generalized rows[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-133](../cdgc/L-CDGC-133.md)
