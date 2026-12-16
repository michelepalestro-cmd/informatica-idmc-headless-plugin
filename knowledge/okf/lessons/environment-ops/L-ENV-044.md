---
type: "IDMC Lesson"
title: "A .gitignore does not untrack committed files, and removing a key file does not revoke it"
description: "A `.gitignore` rule does not remove a file that is already tracked: run `git rm --cached`, commit, and rotate anything that reached history (gateway identity files, literal service keys in config)."
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-044"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A .gitignore does not untrack committed files, and removing a key file does not revoke it

A `.gitignore` rule does not remove a file that is already tracked: run `git rm --cached`, commit, and rotate anything that reached history (gateway identity files, literal service keys in config). A committed service-account key stays valid until the key itself is deleted (`gcloud iam service-accounts keys delete`); moving the file or rewriting history is hygiene, not the fix. After rotating, confirm in the cloud audit logs that the old key id shows no further use.

# Evidence

The old key id showed zero activity after rotation; a registration file was untracked and its secret queued for rotation[^evidence]

[^evidence]: Field evidence
