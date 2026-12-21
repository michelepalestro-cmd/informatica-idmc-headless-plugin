---
type: "IDMC Lesson"
title: "pullByCommitHash and commit/{hash} can search project-level repositories: searchCustomRepositories and repoConnectionId"
description: "`POST /public/core/v3/pullByCommitHash {\"commitHash\":\"<hash>\",\"searchCustomRepositories\":true,\"repoConnectionId\":\"<repoConnId>\",\"relaxObjectSpecificationValidation\":true}` pulls every object in one commit."
tags: ["migration", "route"]
x-idmc-id: "L-MIG-112"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# pullByCommitHash and commit/{hash} can search project-level repositories: searchCustomRepositories and repoConnectionId

`POST /public/core/v3/pullByCommitHash {"commitHash":"<hash>","searchCustomRepositories":true,"repoConnectionId":"<repoConnId>","relaxObjectSpecificationValidation":true}` pulls every object in one commit. `GET /public/core/v3/commit/<hash>?searchCustomRepositories=true&repoConnectionId=<id>` reads a commit's details. Without these flags only the org's global repository is searched, so a hash that was committed to a project-level repository looks missing. Get the repo connection ids from `GET /public/core/v3/repositoryConnection?projectNames=<a>,<b>`. `relaxObjectSpecificationValidation:true` (also accepted on `pull`) ignores objectSpecification entries whose sources are not in the pulled assets. Refines [L-MIG-097](../migration/L-MIG-097.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
