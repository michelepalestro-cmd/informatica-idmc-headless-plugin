---
type: "IDMC Lesson"
title: "Give IDMC its own database user, with least privilege"
description: "When other services share a database's default user, create a dedicated user for IDMC connections instead of changing the default user's password, which would break the other services."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-012"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Give IDMC its own database user, with least privilege

When other services share a database's default user, create a dedicated user for IDMC connections instead of changing the default user's password, which would break the other services. Connections created during a proof of concept often reuse the containers' own credentials; replace them with least-privilege, read-only users before the integration is more than a POC. Newer evidence: [L-CONN-135](../connections/L-CONN-135.md).

# Evidence

Connections tested 200 with a dedicated user (2026-08-20); open item recorded (2026-07-26)[^evidence]

[^evidence]: Field evidence
