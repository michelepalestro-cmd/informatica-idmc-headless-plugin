---
type: "IDMC Lesson"
title: "There is no HEAD or OPTIONS: probe a write verb with an empty POST"
description: "IDMC offers no preflight discovery."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-027"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# There is no HEAD or OPTIONS: probe a write verb with an empty POST

IDMC offers no preflight discovery. POST an empty body: `400` / `415` / `422` means the verb exists and the body is wrong; a `500` naming a null field (for example `Cannot invoke Object.getClass() because o is null`) means the handler parsed and ran; `405` means the verb does not exist. An empty body cannot create anything, so the probe is safe.

# Evidence

How an ingestion task create, a reference-data search and a runtime-environment create were shown to exist[^evidence]

[^evidence]: Field evidence
