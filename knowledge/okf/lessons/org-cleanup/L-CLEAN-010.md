---
type: "IDMC Lesson"
title: "Re-create a user with `name` and `groups`, and test one seat before a batch"
description: "`POST /public/core/v3/users` with `{\"name\":\"<login>\",\"firstName\":\"<first>\",\"lastName\":\"<last>\",\"email\":\"<email>\",\"groups\":[\"<groupId>\"]}`: the identity key is `name` (`userName` gives 400), `groups` is a list of plain i…"
tags: ["org-cleanup", "route"]
x-idmc-id: "L-CLEAN-010"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Re-create a user with `name` and `groups`, and test one seat before a batch

`POST /public/core/v3/users` with `{"name":"<login>","firstName":"<first>","lastName":"<last>","email":"<email>","groups":["<groupId>"]}`: the identity key is `name` (`userName` gives 400), `groups` is a list of plain id strings, and at least one role or group is required. Snapshot before any batch delete-and-recreate and test the recreate on one seat first, because a wrong body once left 27 seats deleted.

# Evidence

400 on the wrong key; one batch that lost 27 seats (2026-07-09)[^evidence]

[^evidence]: Field evidence
