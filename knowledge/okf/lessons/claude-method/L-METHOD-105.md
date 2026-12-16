---
type: "IDMC Lesson"
title: "Reorganizing files while other sessions run"
description: "Several sessions reorganizing the same tree race, lose moves and write contradictory maps and undo logs: check for other active sessions and recent archive folders first, prefer additive work, and keep fixes surgical."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-105"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-17"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reorganizing files while other sessions run

Several sessions reorganizing the same tree race, lose moves and write contradictory maps and undo logs: check for other active sessions and recent archive folders first, prefer additive work, and keep fixes surgical. Many files are outputs of generators with hard-coded paths (move the generator's target, not just the file), and apparent duplicates may be builder inputs. When the tree is not fully tracked by git, a reversible undo log (one line per move) is the only undo path.

# Evidence

Five same-day reorg archives and a file moved mid-operation by a parallel session[^evidence]

[^evidence]: Field evidence
