---
type: "IDMC Lesson"
title: "One org with two runtime environments before production; split production into its own org at a trigger"
description: "Two runtime environments in one org share one control plane, login and catalog, which is fine before production."
tags: ["migration", "decision"]
x-idmc-id: "L-MIG-032"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One org with two runtime environments before production; split production into its own org at a trigger

Two runtime environments in one org share one control plane, login and catalog, which is fine before production. Move production to its own org when real customer or financial data arrives at volume, a compliance review needs it, or billing must be separated; the split follows the org-to-org runbook (new org, agent, connections, promotion by cross-org export and import, then remove the production runtime from the shared org). Keep an environment manifest and a parity script as the source of truth.

# Evidence

isolation audit 9/9 checks and a green parity script (2026-07-06)[^evidence]

[^evidence]: Field evidence
