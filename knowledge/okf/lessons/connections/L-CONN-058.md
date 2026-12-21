---
type: "IDMC Lesson"
title: "Salesforce connection for CDI: user, password and token as top-level fields, API v64 or newer"
description: "The v2 Salesforce connection keeps `username`, `password` and `securityToken` as top-level fields (not in `connParams`); from an IP range the Salesforce org trusts, an empty `securityToken` worked."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-058"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce connection for CDI: user, password and token as top-level fields, API v64 or newer

The v2 Salesforce connection keeps `username`, `password` and `securityToken` as top-level fields (not in `connParams`); from an IP range the Salesforce org trusts, an empty `securityToken` worked. Use a connection on Salesforce API version 64 or newer. When the Secure Agent's Salesforce connector misbehaved (cause not recorded), the Salesforce tasks ran on the Informatica Cloud Hosted Agent; after a migration the same tasks ran on a self-hosted agent. The integration user needs field-level security on every field it writes. For a low-risk demo target: a Developer Edition org, a standard object, plain Insert (no external id), an API user plus security token, Salesforce as target only, and deleting test records between rehearsals.

# Evidence

Connection tested 200 without a token from a trusted host (2026-09-28); tasks ran on the hosted agent (2026-09-25)[^evidence]

[^evidence]: Field evidence
