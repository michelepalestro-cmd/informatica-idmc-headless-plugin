---
type: "IDMC Lesson"
title: "Upload an IDMC import package from a CAI service connector: one attachment input named 'package', multipart"
description: "Give the action a single input `<parameter name=\"package\" type=\"attachment\"/>` and bind `POST {$base_url}/public/core/v3/import/package`."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-190"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Upload an IDMC import package from a CAI service connector: one attachment input named 'package', multipart

Give the action a single input `<parameter name="package" type="attachment"/>` and bind `POST {$base_url}/public/core/v3/import/package`. The vendor connector sets the header `Content-Type: multipart/form-data` with an empty `<body/>`; a community connector instead uses `<body generateUsing="Form"/>`; in both the parameter name becomes the multipart part name. Turn base64 text (for example a file read from Git) into the attachment with `sff:createAttachmentFromBase64("package.zip", $b64, "application/zip")`, start the import with `POST /public/core/v3/import/<jobId>` (the vendor sample sends no body, i.e. the default import spec), then poll `GET /public/core/v3/import/<jobId>` every 5 s and read `?expand=objects` for per-object results. Refines [L-CAI-183](../cai/L-CAI-183.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
