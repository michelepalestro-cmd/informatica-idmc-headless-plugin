---
type: "IDMC Lesson"
title: "Check which environment and which checkout a piece of evidence came from"
description: "A monitoring or test result from a dev overlay does not prove production: before closing an item, confirm the host, datasource and config the evidence came from, and report UNKNOWN when evidence for an environment is mi…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-050"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check which environment and which checkout a piece of evidence came from

A monitoring or test result from a dev overlay does not prove production: before closing an item, confirm the host, datasource and config the evidence came from, and report UNKNOWN when evidence for an environment is missing. Verify code against the working tree and branch actually deployed (a local clone can be far behind), diff the deployed copy against your local copy before overwriting in either direction, and re-check your on-host edits after agent or container restarts, which can revert patched files.

# Evidence

A 'done' monitoring item reflected the dev overlay; a stale local push reverted a server-side fix[^evidence]

[^evidence]: Field evidence
