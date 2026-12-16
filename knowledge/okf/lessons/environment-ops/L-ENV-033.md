---
type: "IDMC Lesson"
title: "Services keep their old environment until restarted through their launcher"
description: "A daemon that launches a configurable program via an env var keeps its old environment when the file or the variable changes, which can make every request fail instantly (\"unrecognized arguments\"): restart it through it…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-033"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Services keep their old environment until restarted through their launcher

A daemon that launches a configurable program via an env var keeps its old environment when the file or the variable changes, which can make every request fail instantly ("unrecognized arguments"): restart it through its launcher and verify with one real run. Never restart a service that tails and finalizes runs while a run is active.

# Evidence

Runs completed after a launcher restart[^evidence]

[^evidence]: Field evidence
