---
type: "IDMC Lesson"
title: "Commit host tooling without secrets"
description: "Keep credentials in separate files read at run time (creds, session caches, key JSON) and gitignore them with logs, locks and caches; commit an example config instead of a helper that embeds credentials; run a staged se…"
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-046"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Commit host tooling without secrets

Keep credentials in separate files read at run time (creds, session caches, key JSON) and gitignore them with logs, locks and caches; commit an example config instead of a helper that embeds credentials; run a staged secret-scan gate on the tree before every commit, anchoring PEM detection at line start (code that strips PEM headers otherwise false-positives).

# Evidence

Secret scan clean on the committed tooling[^evidence]

[^evidence]: Field evidence
