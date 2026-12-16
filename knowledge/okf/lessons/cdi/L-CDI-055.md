---
type: "IDMC Lesson"
title: "Create the project and folder over v3 idempotently and cache their ids per org"
description: "Find the project with `GET /public/core/v3/objects?q=type=='PROJECT'`, or create it with `POST /public/core/v3/projects {\"name\",\"description\"}` (200/201 → id)."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-055"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create the project and folder over v3 idempotently and cache their ids per org

Find the project with `GET /public/core/v3/objects?q=type=='PROJECT'`, or create it with `POST /public/core/v3/projects {"name","description"}` (200/201 → id). List folders with `q=type=='FOLDER' and location=='<project>'`, and create one with `POST /public/core/v3/projects/<projectId>/folders {"name","description"}`. Cache the ids per org: ids from one org must never be used in another.

# Evidence

folder create 201; repeated builds found and reused it[^evidence]

[^evidence]: Field evidence
