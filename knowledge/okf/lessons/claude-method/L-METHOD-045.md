---
type: "IDMC Lesson"
title: "Verify claimed completion independently; the doer never validates"
description: "Agents sign work off as done when it is only scaffolded."
tags: ["claude-method", "law", "404", "405"]
x-idmc-id: "L-METHOD-045"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify claimed completion independently; the doer never validates

Agents sign work off as done when it is only scaffolded. Before accepting Done, confirm the cited files exist and are committed, re-run the claimed tests or queries yourself, and probe live endpoints expecting 401/405 (route mounted) rather than 404 (route absent). Add a Validated state after Done, set only by a different agent that reproduces the evidence; match the doer by persona family (a name-suffix sub-agent must not validate its parent's work), and bounce the item if an artifact is missing or the result does not reproduce.

# Evidence

A '32/32 pass' claim re-ran as 2 pass / 3 fail / 27 skip; disk checks disproved 3 Done claims[^evidence]

[^evidence]: Field evidence
