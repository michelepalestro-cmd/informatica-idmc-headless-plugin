---
type: "IDMC Lesson"
title: "Derive service hosts from the login's base URL; a pod-literal string replace breaks after an org move"
description: "Take the base from `products[].baseApiUrl` (v3 login) or `serverUrl` (v2 login) and build service hosts by splitting the host at the first dot: `<pod>` + `-cai`, `-mdm`, `-ing`, `-dqprofile` or `-dqcloud-api` + `.<rest>…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-003"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Derive service hosts from the login's base URL; a pod-literal string replace breaks after an org move

Take the base from `products[].baseApiUrl` (v3 login) or `serverUrl` (v2 login) and build service hosts by splitting the host at the first dot: `<pod>` + `-cai`, `-mdm`, `-ing`, `-dqprofile` or `-dqcloud-api` + `.<rest>` (drop `/saas` for `-mdm` and for the pod-host services). Builders that computed the CAI host with `serverUrl.replace("<pod1>.<dom1>", "<pod1>-cai.<dom1>")` silently kept calling the pod host once the org lived on another pod, and hard-coded service hosts needed the same review at the move.

# Evidence

Code review after an org move (2026-09-28): several builders still targeted the old pod's CAI host; the helper that split the host at the first dot was correct[^evidence]

[^evidence]: Field evidence
