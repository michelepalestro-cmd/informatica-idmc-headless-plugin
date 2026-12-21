---
type: "IDMC Lesson"
title: "REPO_17314: taskflows that share tasks cannot overlap"
description: "Starting a linear taskflow while another taskflow that runs the same tasks is running fails with `REPO_17314` \"Another instance of the Linear Taskflow is currently running\"."
tags: ["cdi", "error", "REPO_17314"]
x-idmc-id: "L-CDI-078"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REPO_17314: taskflows that share tasks cannot overlap

Starting a linear taskflow while another taskflow that runs the same tasks is running fails with `REPO_17314` "Another instance of the Linear Taskflow is currently running". Two orchestrators firing the same tasks get the same error. Keep on-demand subset lanes out of a quiet window around the scheduled full run (e.g. 7 minutes before to 1 minute after), make lanes mutually exclusive, or remove the subset taskflows.

# Evidence

the collision retired a cron runner; the quiet-window fix held[^evidence]

[^evidence]: Field evidence
