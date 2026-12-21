---
type: "IDMC Lesson"
title: "Derive the CAI host from the login base URL; a pod-literal string replace breaks after a move"
description: "Build `<pod>-cai.<rest-of-host>` from `products[].baseApiUrl` or `serverUrl` by inserting `-cai` after the first host label."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Derive the CAI host from the login base URL; a pod-literal string replace breaks after a move

Build `<pod>-cai.<rest-of-host>` from `products[].baseApiUrl` or `serverUrl` by inserting `-cai` after the first host label. Scripts that did `serverUrl.replace('<pod1>.<dom1>', '<pod1>-cai.<dom1>')`, or hard-coded a CAI host, silently kept calling the old pod after the org moved.

# Evidence

code review of the CAI builders during a cutover (2026-09-28)[^evidence]

[^evidence]: Field evidence
