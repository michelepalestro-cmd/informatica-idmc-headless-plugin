---
type: "IDMC Lesson"
title: "gcloud's active account is global state: pin the account on every call"
description: "`gcloud auth activate-service-account` makes the service account the active account for every later command on the machine, so SSH and IAP commands that need the human account fail until `gcloud config set account <huma…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-009"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# gcloud's active account is global state: pin the account on every call

`gcloud auth activate-service-account` makes the service account the active account for every later command on the machine, so SSH and IAP commands that need the human account fail until `gcloud config set account <human>` is run again, and scheduled jobs that self-heal by activating a service account silently flip it for everyone. Pin `--account=<user>` or `CLOUDSDK_CORE_ACCOUNT` per call instead of relying on the global setting.

# Evidence

SSH failed after a service-account activation until the account was reset; a peer's switch broke an IAP hop[^evidence]

[^evidence]: Field evidence
