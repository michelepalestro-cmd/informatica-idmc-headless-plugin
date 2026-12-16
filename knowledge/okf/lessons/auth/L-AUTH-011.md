---
type: "IDMC Lesson"
title: "A result proven on one org or pod is not evidence for another"
description: "Route availability, accepted session types and error behaviour differ by pod, org and licensed engine; for example, one pod's profiling service rejected the v2 session that another pod's accepted."
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-011"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A result proven on one org or pod is not evidence for another

Route availability, accepted session types and error behaviour differ by pod, org and licensed engine; for example, one pod's profiling service rejected the v2 session that another pod's accepted. Re-probe every route in the org you are working in, store host, header, path, status and date with each verdict, and work in one org per session unless told otherwise. Newer evidence: [L-METHOD-155](../claude-method/L-METHOD-155.md).

# Evidence

Live A/B across two orgs (2026-07-25/26); profiling session difference between two pods (2026-09-28)[^evidence]

[^evidence]: Field evidence
