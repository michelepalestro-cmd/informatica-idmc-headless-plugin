---
type: "IDMC Lesson"
title: "Probe a production or shared login with one serial session and reversible probes"
description: "When exploring an org through a production or shared login, use one serial session (no parallel logins), make only reversible probes (create then delete, verify zero residue), spend nothing, move as little data as possi…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-069"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Probe a production or shared login with one serial session and reversible probes

When exploring an org through a production or shared login, use one serial session (no parallel logins), make only reversible probes (create then delete, verify zero residue), spend nothing, move as little data as possible, and log each probe with its cleanup. A shared login and a serialized host channel are effectively single-tenant: concurrent sessions collide.

# Evidence

Probe tasks created and deleted with zero residue[^evidence]

[^evidence]: Field evidence
