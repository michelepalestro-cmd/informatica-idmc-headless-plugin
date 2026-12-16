---
type: "IDMC Lesson"
title: "IDMC native source control with a self-hosted GitLab: choose Platform = On-Premise, and Git traffic goes through a runtime environment's GitRepoConnectApp"
description: "IDMC source control supports GitHub and GitLab (cloud or self-hosted), Bitbucket (self-hosted, or cloud for Data Integration assets only) and Azure DevOps (cloud only)."
tags: ["migration", "route", "400", "VCS_029"]
x-idmc-id: "L-MIG-095"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDMC native source control with a self-hosted GitLab: choose Platform = On-Premise, and Git traffic goes through a runtime environment's GitRepoConnectApp

IDMC source control supports GitHub and GitLab (cloud or self-hosted), Bitbucket (self-hosted, or cloud for Data Integration assets only) and Azure DevOps (cloud only). For a GitLab on your own domain set Administrator > Settings > Source Control > Platform = On-Premise and pick a runtime environment: the agent's GitRepoConnectApp service keeps a clone of only the configured branch under `<agent_home>/apps/GitRepoConnectApp/data/git_repository/`, so the Git host never has to be reachable from the vendor cloud, but every agent in that runtime environment must reach it over HTTPS. OAuth works only for cloud repos. As you type the repository URL the UI calls `GET /vcs/api/v1/remoteRepo/lookupConnectionType?uri=<repo_url>`; for a self-hosted host it returns `{"type":"ONPREM_GIT"}`, which tells you Cloud mode is the wrong choice. Before the org is configured, related calls answer 'The connection to the source control repository for this organization cannot be found', and an intermediate URL value can return 400 `VCS_029` 'The source control repository URL is not valid'.

# Evidence

Vendor Administrator source-control pages (updated Aug 2026) read 2026-10-02; live XHR capture: lookupConnectionType -> ONPREM_GIT for a self-hosted GitLab URL, an earlier 400 VCS_029 on the same field (2026-10-03)[^evidence]

[^evidence]: Field evidence
