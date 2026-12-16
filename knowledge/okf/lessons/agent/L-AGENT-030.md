---
type: "IDMC Lesson"
title: "One login sees every runtime environment: loop them all and count them first"
description: "A single org login enumerates all runtime environments, so one collector can monitor several environments."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-030"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One login sees every runtime environment: loop them all and count them first

A single org login enumerates all runtime environments, so one collector can monitor several environments. Iterate every RE, agent and connection (remove any `break` after the first element) and stamp an environment label or `re_id` on every row. Enumerate the REs from the API before asserting 'all N agents healthy'; an assertion written for a third agent that does not exist is wrong by construction.

# Evidence

Pre-fix collector captured 1 RE; post-fix 2 env rows (2026-07-04 to 2026-07-08)[^evidence]

[^evidence]: Field evidence
