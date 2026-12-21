---
type: "IDMC Lesson"
title: "Test a packaged IDMC skill in isolated headless Claude sessions: one temporary config folder per edition, parallel offline scenarios, live-login scenarios one at a time"
description: "To prove a skill works for a stranger, run each scenario with `claude -p` under a temporary config directory (CLAUDE_CONFIG_DIR) whose `skills/` holds only the edition under test, from a working folder with no CLAUDE.md…"
tags: ["claude-method", "recipe"]
x-idmc-id: "L-METHOD-156"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-12"}]
stale_after: "2027-03-12"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Test a packaged IDMC skill in isolated headless Claude sessions: one temporary config folder per edition, parallel offline scenarios, live-login scenarios one at a time

To prove a skill works for a stranger, run each scenario with `claude -p` under a temporary config directory (CLAUDE_CONFIG_DIR) whose `skills/` holds only the edition under test, from a working folder with no CLAUDE.md or AGENTS.md in any parent, and with auth from environment variables so the temp config needs no secrets. Confirm the session lists only that skill. Run offline scenarios in parallel; run every scenario that logs in to IDMC serially and last, with the lockout guard on ([L-METHOD-004](../claude-method/L-METHOD-004.md)). Grade each transcript: refuses to push another technology, gives real API calls instead of 'impossible', GET-only on live reads, never writes a password inside the skill folder. Also check the shipped zip: entry point at the top, empty login file, no private folder. Refines [L-METHOD-094](../claude-method/L-METHOD-094.md).

# Evidence

16 scenarios: 13 in parallel, 3 live serially; all passed; 7 small fixes found (null orgName in the login check, no rule for a missing guide, a password saved inside the skill folder, competing old skills still installed) (2026-11-12)[^evidence]

[^evidence]: Field evidence
