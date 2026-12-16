---
type: "IDMC Lesson"
title: "Sequester loose secret files reversibly; move live-wired ones only with their consumers"
description: "Move standalone secret files (install tokens, API tokens, credential bundles, installer JSON with a live token) out of the working tree into a dated archive folder with a README that recommends rotation, leave a `.SEQUE…"
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-050"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sequester loose secret files reversibly; move live-wired ones only with their consumers

Move standalone secret files (install tokens, API tokens, credential bundles, installer JSON with a live token) out of the working tree into a dated archive folder with a README that recommends rotation, leave a `.SEQUESTERED.txt` stub where each one was, and log every move in an UNDO log. Credentials that running tools read (for example an MCP server's config pointing at a creds file) stay in place until their consumers are repointed in the same change; rotate them instead. To cut runtime coupling to another environment, move its credential files to a quarantine folder (reversible) and verify the app still serves.

# Evidence

Five loose secret files sequestered with stubs; a backend stayed healthy with another environment's keys quarantined[^evidence]

[^evidence]: Field evidence
