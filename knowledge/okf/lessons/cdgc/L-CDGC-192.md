---
type: "IDMC Lesson"
title: "A catalog source scans on its own runtime environment, not on the bound connection's: use that to scan a SaaS source whose agent cannot sign in"
description: "A Salesforce catalog source binds a connection by `ConnectionId` but runs on the runtime environment set in `globalConfigOptions` > Execution > Runtime Settings."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-192"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog source scans on its own runtime environment, not on the bound connection's: use that to scan a SaaS source whose agent cannot sign in

A Salesforce catalog source binds a connection by `ConnectionId` but runs on the runtime environment set in `globalConfigOptions` > Execution > Runtime Settings. A connection whose own agent failed every test with LOGIN_MUST_USE_SECURITY_TOKEN (that agent's IP is not trusted by the Salesforce org) scanned with Test Connection COMPLETED when the catalog source ran on another agent whose IP is trusted. The mapping tasks keep running where they are. Objects the integration user cannot see are not cataloged: after the reference MERGE they stay grey references until the permission set grants them and the source is rescanned.

# Evidence

Salesforce catalog source on a connection whose agent fails login: scan PARTIAL_COMPLETED, test connection COMPLETED, 2 of 3 filtered objects cataloged (the third lacks object permission) (2026-10-12)[^evidence]

[^evidence]: Field evidence
