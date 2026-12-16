---
type: "IDMC Lesson"
title: "Write to Salesforce from CAI with your own REST service connector and a Connected App"
description: "The built-in CAI Salesforce connector needs the ModifyMetadata permission, which breaks least privilege for an integration user."
tags: ["cai", "decision"]
x-idmc-id: "L-CAI-058"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Write to Salesforce from CAI with your own REST service connector and a Connected App

The built-in CAI Salesforce connector needs the ModifyMetadata permission, which breaks least privilege for an integration user. Build a REST service connector instead: a `Get_Token` action doing the OAuth 2.0 client-credentials grant against the org's token URL (outputs `access_token`, `instance_url`), and upsert actions doing `PATCH <instance_url>/services/data/v<nn>/sobjects/<Object>/<ExtIdField>/<value>` with `Authorization: Bearer <token>` (an idempotent create-or-update). Link parents through external-id relationship fields (`"<Parent>__r":{"<ParentExtIdField>":"<value>"}`). Build your own connector and connection rather than copying someone else's.

# Evidence

a Contact about 2 s after a sign-up; a child record 1.35 s after a database update (2026-09-25)[^evidence]

[^evidence]: Field evidence
