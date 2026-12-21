---
type: "IDMC Lesson"
title: "Send a file's raw bytes from a CAI process: createAttachmentFromBase64, then a REST action with an attachment input and an empty body"
description: "On the Cloud Server a process can PUT binary content with no disk and no agent."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-155"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Send a file's raw bytes from a CAI process: createAttachmentFromBase64, then a REST action with an attachment input and an empty body

On the Cloud Server a process can PUT binary content with no disk and no agent. Turn the base64 text into an attachment with `sff:createAttachmentFromBase64($temp.file, $temp.b64, 'application/pdf')`, where the temp field is typed attachment. In the service connector, give the action one input of `type="attachment"` and a `restSimpleBinding` with an empty `<body></body>`: the connector then sends the attachment itself as the request body. Proven against Azure Blob Storage Put Blob: `PUT https://{$account}.blob.core.windows.net/{$container}/{$blob}?{$sas}` with headers `x-ms-blob-type: BlockBlob`, `x-ms-version: 2021-08-06`, `Content-Type` and `x-ms-blob-content-type` set to the file's MIME type, and `Accept-Encoding: identity`. It answered 201. Keep the SAS (create and write, container scope) in an encrypted connection attribute set with asset/v1/update ([L-CAI-132](../cai/L-CAI-132.md)). URL-encode the blob name, set failOnError false and branch on the status field ([L-CAI-129](../cai/L-CAI-129.md)). The same action against a storage account with hierarchical namespace (ADLS Gen2) also answered 201, and the file read back MD5-identical through the DFS endpoint. Microsoft Graph decodes base64 inside a JSON batch ([L-CAI-149](../cai/L-CAI-149.md)); Azure Storage has no such route, so use the attachment form there. It should suit any REST API that takes a binary body, but only Azure was tested.

# Evidence

Put Blob 201 on every button press, the blob MD5-identical to the source file each time; the same Put Blob into a hierarchical-namespace account 201 and its DFS read MD5-identical (2026-10-26)[^evidence]

[^evidence]: Field evidence
