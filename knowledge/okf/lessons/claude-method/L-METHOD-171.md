---
type: "IDMC Lesson"
title: "Do not type IDMC response structs from the docs alone: capture a live body and make fakes reproduce live failures"
description: "In one Claude-built IDMC CLI, more than a dozen fixes were shapes taken from documentation that the live API did not match: list wrappers (`{schedules:[]}`, `{entries:[]}`), objects typed as strings (user groups, roles,…"
tags: ["claude-method", "pattern", "405"]
x-idmc-id: "L-METHOD-171"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not type IDMC response structs from the docs alone: capture a live body and make fakes reproduce live failures

In one Claude-built IDMC CLI, more than a dozen fixes were shapes taken from documentation that the live API did not match: list wrappers (`{schedules:[]}`, `{entries:[]}`), objects typed as strings (user groups, roles, privileges), wrong singular/plural paths (`securityLog`, `runtimeEnvironment`), verbs the path does not allow (405 on `GET /users/<id>`, `PUT /userGroups/<id>`), a missing `@type` and a root-level field the API rejects. One regression shipped because the test fake answered a batch lookup with partial results while the real API fails the whole batch (`V3API_LookupError_012`). Before writing a client struct, capture one real response; make fakes return the real error shapes; and record in the change note which findings were verified live and when.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
