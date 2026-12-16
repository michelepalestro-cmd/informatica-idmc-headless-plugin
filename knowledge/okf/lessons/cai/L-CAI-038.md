---
type: "IDMC Lesson"
title: "Anonymous endpoints run as CAI_Anonymous_<orgIdV3> and are open to anyone with the URL"
description: "Processes deployed with anonymous access run as the org's system user `CAI_Anonymous_<orgIdV3>`; deleting that user in a user cleanup breaks every public endpoint."
tags: ["cai", "security", "HTTP 500"]
x-idmc-id: "L-CAI-038"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anonymous endpoints run as CAI_Anonymous_<orgIdV3> and are open to anyone with the URL

Processes deployed with anonymous access run as the org's system user `CAI_Anonymous_<orgIdV3>`; deleting that user in a user cleanup breaks every public endpoint. Anyone who has an anonymous URL can invoke the process, so anonymous access suits demos and side-effect-free decisions; for production writes use Allowed Users/Groups or API Gateway OAuth. Anonymous endpoints on `/active-bpel/public/rt/<orgIdV3>/<process>` answer an unauthenticated GET from the internet with HTTP 500, not 401, and the URLs are predictable from the org id and the process name: require authentication or front them with an API gateway before they sit in an application's request path ([L-CAI-088](../cai/L-CAI-088.md)). Newer evidence: [L-CAI-163](../cai/L-CAI-163.md).

# Evidence

the user kept through a 29-user cleanup (2026-09-28); anonymous write endpoints flagged in an architecture review (2026-09-28); an unauthenticated GET probe answered 500 (2026-10-03)[^evidence]

[^evidence]: Field evidence
