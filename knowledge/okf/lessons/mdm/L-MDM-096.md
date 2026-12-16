---
type: "IDMC Lesson"
title: "Bulk MDM snapshot: Egress job POST <mdm host>/job/public/api/v1/jobInstance/Egress to a file target"
description: "For a full local copy, rather than paging Search 10,000 records at a time, the client's design notes name `POST https://<pod>-mdm.<domain>.informaticacloud.com/job/public/api/v1/jobInstance/Egress` with a body naming th…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-096"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk MDM snapshot: Egress job POST <mdm host>/job/public/api/v1/jobInstance/Egress to a file target

For a full local copy, rather than paging Search 10,000 records at a time, the client's design notes name `POST https://<pod>-mdm.<domain>.informaticacloud.com/job/public/api/v1/jobInstance/Egress` with a body naming the entity (`sourceSystem: <businessEntity>`), `targetSystem: File` (CSV or a flat file) and the field list. The platform writes the file to its storage, and you download it through the job APIs. Documented in the repo only, not implemented.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
