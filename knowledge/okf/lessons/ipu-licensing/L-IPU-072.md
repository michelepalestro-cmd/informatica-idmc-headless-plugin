---
type: "IDMC Lesson"
title: "Update a sub-org's licences: PUT /public/core/v3/license/org/<subOrgId> is a full overwrite; GET, edit, PUT back"
description: "Logged in to the PARENT org as an admin, `PUT <baseApiUrl>/public/core/v3/license/org/<subOrgId22>` with {customLicenses:[{licenseDef, licenseType TRIAL|SUBSCRIPTION|FREE|NONE, expirationDate}], assignedEditions:[{editi…"
tags: ["ipu-licensing", "recipe"]
x-idmc-id: "L-IPU-072"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Update a sub-org's licences: PUT /public/core/v3/license/org/<subOrgId> is a full overwrite; GET, edit, PUT back

Logged in to the PARENT org as an admin, `PUT <baseApiUrl>/public/core/v3/license/org/<subOrgId22>` with {customLicenses:[{licenseDef, licenseType TRIAL|SUBSCRIPTION|FREE|NONE, expirationDate}], assignedEditions:[{edition, expirationDate}], customLimits:[{limitDefinition, value (-1 = unlimited)}]} replaces the sub-org's licences with exactly what is sent. Anything omitted is removed, so always GET the same path first, modify the returned object and PUT it back; keep the GET as a rollback copy.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
