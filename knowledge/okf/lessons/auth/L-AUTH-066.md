---
type: "IDMC Lesson"
title: "PUT /public/core/v3/users/{id}/addRoles exists, but a successful add was never observed"
description: "A helper read the user with `GET /public/core/v3/users?q=userName==\"<login>\"`, took role ids from `GET /public/core/v3/roles` and called `PUT /public/core/v3/users/<userId>/addRoles` with body `{\"roles\":[\"<roleId>\"]}` a…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-066"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PUT /public/core/v3/users/{id}/addRoles exists, but a successful add was never observed

A helper read the user with `GET /public/core/v3/users?q=userName=="<login>"`, took role ids from `GET /public/core/v3/roles` and called `PUT /public/core/v3/users/<userId>/addRoles` with body `{"roles":["<roleId>"]}` and header `INFA-SESSION-ID`. The only recorded answer was the error "license status is not enabled" for the Monitor and Operator roles in a shared org, which shows the route is live; a successful add was never observed.

# Evidence

Helper code plus one recorded licence error (2026-09-24)[^evidence]

[^evidence]: Field evidence
