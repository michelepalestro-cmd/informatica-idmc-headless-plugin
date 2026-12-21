---
type: "IDMC Lesson"
title: "Connector lookups have no operation context of their own; saving a mapping redeploys its tasks"
description: "Designer calls that take a connection operation context accept READ and WRITE only: a lookup uses the READ settings, so there is no separate lookup configuration to look for."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-228"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connector lookups have no operation context of their own; saving a mapping redeploys its tasks

Designer calls that take a connection operation context accept READ and WRITE only: a lookup uses the READ settings, so there is no separate lookup configuration to look for. Saving a mapping in the designer ends with `POST /saas/app/da/dTemplatesXHR.do?actionMethod=autodeploy` (`daId` = the v2 mapping id), which redeploys every task on it, so a mapping save changes what the next task run executes without touching the task.

# Evidence

designer request log of a lookup's metadata calls and of a mapping save followed by the autodeploy call[^evidence]

[^evidence]: Field evidence
