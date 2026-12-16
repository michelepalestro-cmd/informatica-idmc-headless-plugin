---
type: "IDMC Lesson"
title: "Bursts of cloud management calls from a proxied laptop get reset"
description: "Management-plane PATCH calls sent in tight bursts from behind an enterprise proxy were intermittently reset, while isolated calls with retries succeeded."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-015"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-20"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bursts of cloud management calls from a proxied laptop get reset

Management-plane PATCH calls sent in tight bursts from behind an enterprise proxy were intermittently reset, while isolated calls with retries succeeded. Space bulk management calls out and retry each one.

# Evidence

Intermittent resets during a tagging pass[^evidence]

[^evidence]: Field evidence
