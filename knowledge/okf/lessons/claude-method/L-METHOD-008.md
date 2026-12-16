---
type: "IDMC Lesson"
title: "Establish the org first, and make destructive scripts prove it from a live read"
description: "At the start of every session derive the org name, both org-id shapes (6-character v2, 22-character v3), the pod, the domain label and the base URL from `POST https://<domain>.informaticacloud.com/saas/public/core/v3/lo…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-008"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Establish the org first, and make destructive scripts prove it from a live read

At the start of every session derive the org name, both org-id shapes (6-character v2, 22-character v3), the pod, the domain label and the base URL from `POST https://<domain>.informaticacloud.com/saas/public/core/v3/login` (`products[].baseApiUrl`), `GET /api/v2/org` and `GET /api/v2/agent`; a proven row from one org or pod is not evidence for another. Before any delete or bulk write, assert the org from a live read (`GET /api/v2/org` must return the expected `id`), not from a variable, because the same script may run under the other org's switch file.

# Evidence

An owner asked which org a cleanup was deleting from; the live read answered it[^evidence]

[^evidence]: Field evidence
