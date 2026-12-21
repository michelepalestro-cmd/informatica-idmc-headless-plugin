---
type: "IDMC Lesson"
title: "Parallel agents should each log in and mint their own token instead of sharing a cache"
description: "The June fix for 401s from an overwritten shared cache was a self-minted token per helper."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-081"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-27"}]
stale_after: "2026-10-25"
status: "deprecated"
superseded_by: "/lessons/auth/L-AUTH-031.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parallel agents should each log in and mint their own token instead of sharing a cache

The June fix for 401s from an overwritten shared cache was a self-minted token per helper. Per-script logins later contributed to a lockout, and a shared cache under a file lock replaced the pattern. Was believed 2026-06-27 to 2026-08-19; overturned by [L-AUTH-031](../auth/L-AUTH-031.md).

# Evidence

401s stopped after self-minting (2026-06-27)[^evidence]

[^evidence]: Field evidence
