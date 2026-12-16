---
type: "IDMC Lesson"
title: "No per-catalog-source permission route was found: a user who must not see other sources gets no catalog role"
description: "To show one user only some catalog sources: `GET /ccgf-catalog-source-management/api/v1/datasources/<id>` carries no access-control fields, six guessed sub-resources (`permissions`, `acl`, `acls`, `accessControl`, `acce…"
tags: ["cdgc", "gotcha", "400", "404"]
x-idmc-id: "L-CDGC-195"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No per-catalog-source permission route was found: a user who must not see other sources gets no catalog role

To show one user only some catalog sources: `GET /ccgf-catalog-source-management/api/v1/datasources/<id>` carries no access-control fields, six guessed sub-resources (`permissions`, `acl`, `acls`, `accessControl`, `accessControlList`, `access`) answer 404 'No static resource' exactly like a bogus id, and the platform object-permissions API refuses a catalog-source UUID (400 V3API_AccessControlError_001). Until a route is found, give such a user no catalog role and show the lineage and glossary they need through a BI view fed from the catalog's REST reads.

# Evidence

probes on one catalog source and a bogus twin (2026-10-13)[^evidence]

[^evidence]: Field evidence
