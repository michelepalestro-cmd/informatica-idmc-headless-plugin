---
type: "IDMC Lesson"
title: "After an agent's egress IP changes, add it to Salesforce Network Access through the Metadata API with an admin user; an integration user gets INSUFFICIENT_ACCESS"
description: "A Salesforce connection or catalog source that logs in with a password (no security token) works only from trusted IP ranges (L-CONN-110), so moving the agent to a new host breaks it until the new egress IP is added."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-141"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After an agent's egress IP changes, add it to Salesforce Network Access through the Metadata API with an admin user; an integration user gets INSUFFICIENT_ACCESS

A Salesforce connection or catalog source that logs in with a password (no security token) works only from trusted IP ranges ([L-CONN-110](../connections/L-CONN-110.md)), so moving the agent to a new host breaks it until the new egress IP is added. Headless: retrieve the `Security` settings metadata, add one `ipRanges` entry (start = end = the new IP), deploy, and read the setting back; keep the retrieved file as the undo. The Metadata API needs a user with ModifyAllData or ModifyMetadata: the integration user answered `INSUFFICIENT_ACCESS: use of the Metadata API requires a user with the ModifyAllData or ModifyMetadata permissions`. The Salesforce `sf` CLI used for this crashed on Node 20 (a bundled library needs Node 22+): a portable Node 22 next to it fixed that. Prove with one catalog scan or a Salesforce read task from the new agent. Refines [L-CONN-110](../connections/L-CONN-110.md).

# Evidence

Diff of the deployed setting = exactly one new range, read back with 5 trusted ranges; Test Connection and a Salesforce catalog scan logged in from the new IP (2026-10-19)[^evidence]

[^evidence]: Field evidence
