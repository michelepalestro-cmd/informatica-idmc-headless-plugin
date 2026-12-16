---
type: "IDMC Lesson"
title: "Upload a file to SharePoint with no agent: a CAI process calls Microsoft Graph JSON batching with the base64 content as the body"
description: "On the CAI Cloud Server (no Secure Agent, no disk), a service connector action gets a delegated Graph token with the refresh-token grant, then POSTs `https://graph.microsoft.com/v1.0/$batch` with one request: method PUT…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-149"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Upload a file to SharePoint with no agent: a CAI process calls Microsoft Graph JSON batching with the base64 content as the body

On the CAI Cloud Server (no Secure Agent, no disk), a service connector action gets a delegated Graph token with the refresh-token grant, then POSTs `https://graph.microsoft.com/v1.0/$batch` with one request: method PUT to the drive item's `:/content` path (`/drives/<driveId>/root:/<folder>/<file>:/content`), a Content-Type header for the file, and `body` = the file's base64 text: Graph decodes base64 bodies inside a JSON batch, so the binary never passes through the process as bytes. The base64 can come straight from a warehouse column or a Salesforce ContentVersion. The uploaded PDF was byte-identical (SHA-256) to the source; a loop over 'next untransferred row' plus a log row made it incremental.

# Evidence

Probe and 14 later transfers byte-identical by SHA-256 (2026-10-16)[^evidence]

[^evidence]: Field evidence
