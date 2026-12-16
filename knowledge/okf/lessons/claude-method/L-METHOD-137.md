---
type: "IDMC Lesson"
title: "When the user describes a deployment the board and docs don't show, inventory the live estate before asking: the real build lived on a new VM made in one day by sessions that never wrote to the board"
description: "Asked where a deployment stood, the session searched the task board (every project, closed cards too) and local plan files."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-137"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When the user describes a deployment the board and docs don't show, inventory the live estate before asking: the real build lived on a new VM made in one day by sessions that never wrote to the board

Asked where a deployment stood, the session searched the task board (every project, closed cards too) and local plan files. It found a month-old README and an unrelated six-database plan, presented that, and asked the user, who had to correct it: 'no, there is a new VM'. The real system had been built in about 24 hours by another coding agent's sessions. They left one untriaged card and no project card, so the board could not have answered. The next look worked: list IDMC projects and folders by updateTime (one project, created that day, held 600+ new objects) and list the cloud VMs. Treat the board and README as possibly stale, check the live sources first, and only then report or ask. Refines [L-METHOD-079](../claude-method/L-METHOD-079.md).

# Evidence

IDMC project created 00:35Z, last change 23:48Z the same day: 303 mappings + 301 tasks, 104 taskflows, 28 profiles; board: 1 untriaged card (2026-11-01)[^evidence]

[^evidence]: Field evidence
