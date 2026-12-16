---
type: "IDMC Lesson"
title: "After the cutover, rotate every exposed credential at every touchpoint"
description: "List each exposed credential (a password pasted in chat, secrets carried by packages) and every place that stores or uses it: helper creds files, service env files, catalog-source scanner credentials, and MCP OAuth clie…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-050"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After the cutover, rotate every exposed credential at every touchpoint

List each exposed credential (a password pasted in chat, secrets carried by packages) and every place that stores or uses it: helper creds files, service env files, catalog-source scanner credentials, and MCP OAuth clients that store the user's password (recreate those). Change it at the source, update each touchpoint, clear the lockout-guard block, verify with exactly one login, then restart the consumers.

# Evidence

touchpoint list and rotation script prepared (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
