---
type: "IDMC Lesson"
title: "Do not bind a sub-org connection to the parent's shared runtime environment as a shortcut"
description: "A sub-org connection bound to the parent's shared runtime environment creates fine (200), and its test error changes from `APP_105060` to `error [error [null]]`, which reads as progress but is not: an unroutable bogus h…"
tags: ["auth", "gotcha", "APP_105060"]
x-idmc-id: "L-AUTH-052"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not bind a sub-org connection to the parent's shared runtime environment as a shortcut

A sub-org connection bound to the parent's shared runtime environment creates fine (200), and its test error changes from `APP_105060` to `error [error [null]]`, which reads as progress but is not: an unroutable bogus host returns the identical error, so the result proves no reachability. Install an agent in the sub-org instead.

# Evidence

Bogus-host control returned the identical error (2026-07-26)[^evidence]

[^evidence]: Field evidence
