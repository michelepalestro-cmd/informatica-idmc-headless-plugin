---
type: "IDMC Lesson"
title: "Never delete CAI_Anonymous_<orgIdV3> or the service users that live automation uses"
description: "Processes deployed with anonymous access run through the org's `CAI_Anonymous_<orgIdV3>` user; deleting it breaks every `/active-bpel/public/rt/<orgIdV3>/<process>` URL."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-061"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never delete CAI_Anonymous_<orgIdV3> or the service users that live automation uses

Processes deployed with anonymous access run through the org's `CAI_Anonymous_<orgIdV3>` user; deleting it breaks every `/active-bpel/public/rt/<orgIdV3>/<process>` URL. Keep it, the automation user itself, and any service user that a live process, catalog scanner or OAuth client depends on (search the hosts for the user names first). Anonymous endpoints are open to anyone with the URL: acceptable for a demo, not for production writes.

# Evidence

Kept through a 29-user cleanup (2026-09-28)[^evidence]

[^evidence]: Field evidence
