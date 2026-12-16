---
type: "IDMC Lesson"
title: "v2 task resources mount per pod and per licensed engine"
description: "`/api/v2/dss`, `dtemplate`, `dmask`, `dreplicate`, `plan` and `fileListener` mount per pod and per licensed engine, not per org."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-015"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 task resources mount per pod and per licensed engine

`/api/v2/dss`, `dtemplate`, `dmask`, `dreplicate`, `plan` and `fileListener` mount per pod and per licensed engine, not per org. They were the biggest source of false "not entitled" calls. Never generalize a v2 inventory from one org.

# Evidence

live A/B: 200 on one dm-us org, 404 on a dmp-us sub-org holding 876 privileges[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-176](../cdi/L-CDI-176.md)
