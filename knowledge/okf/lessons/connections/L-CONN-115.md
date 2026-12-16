---
type: "IDMC Lesson"
title: "A ContentVersion new-version insert through the CDI Salesforce connector was rejected although the same fields work over REST"
description: "A generated mapping inserting ContentVersion (ContentDocumentId, Title, PathOnClient, ReasonForChange, and VersionData as base64 text in a string port of native type base64; standard SOAP API, normal mode, API 64.0) fai…"
tags: ["connections", "gotcha", "WRT_8164"]
x-idmc-id: "L-CONN-115"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A ContentVersion new-version insert through the CDI Salesforce connector was rejected although the same fields work over REST

A generated mapping inserting ContentVersion (ContentDocumentId, Title, PathOnClient, ReasonForChange, and VersionData as base64 text in a string port of native type base64; standard SOAP API, normal mode, API 64.0) failed every row with `WRT_8164 ... REQUIRED_FIELD_MISSING ... [Title]` and `INVALID_ARGUMENT_TYPE ... The argument is null or invalid`, although the session log's row data shows Title and VersionData filled. The same five fields sent with REST `POST /services/data/v<nn>/sobjects/ContentVersion` returned 201. Reading VersionData through the connector works ([L-CONN-108](../connections/L-CONN-108.md)). Not tried: a binary-typed port for VersionData, Bulk API mode. Workaround that works: write the file version over REST (a CAI REST connector, or a task's pre-processing command) and keep the mapping for logging.

# Evidence

two rows rejected in three runs with Title present in the row data; REST insert of the same fields 201 (2026-10-13)[^evidence]

[^evidence]: Field evidence
