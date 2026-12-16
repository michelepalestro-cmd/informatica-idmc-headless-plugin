---
type: "IDMC Lesson"
title: "The IDMC session is a 30-minute idle timeout, so a cached session stays valid while calls keep flowing"
description: "Session helpers cached `session.json` on the assumption of a 30-minute idle timeout and reused it while active."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-080"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
status: "deprecated"
superseded_by: "/lessons/auth/L-AUTH-027.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The IDMC session is a 30-minute idle timeout, so a cached session stays valid while calls keep flowing

Session helpers cached `session.json` on the assumption of a 30-minute idle timeout and reused it while active. Long September runs showed the v2 session dies 30 minutes after grant regardless of activity. Was believed 2026-07-05 to 2026-09-27; overturned by [L-AUTH-027](../auth/L-AUTH-027.md).

# Evidence

July helper design (2026-07-05 to 07-08)[^evidence]

[^evidence]: Field evidence
