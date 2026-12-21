---
type: "IDMC Lesson"
title: "Human cloud logins lapse; keep service-account paths for headless work"
description: "A human gcloud token can hit a reauthentication window (\"Reauthentication failed, cannot prompt\") that no background session can refresh, and a warehouse-only service account cannot SSH; a service account that holds IAP…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-008"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Human cloud logins lapse; keep service-account paths for headless work

A human gcloud token can hit a reauthentication window ("Reauthentication failed, cannot prompt") that no background session can refresh, and a warehouse-only service account cannot SSH; a service account that holds IAP-tunnel and SSH rights on the jump VM can (`gcloud compute scp|ssh <jump-vm> --account=<service-account> --tunnel-through-iap`, the account pinned on every call, [L-ENV-009](../environment-ops/L-ENV-009.md)), and it ran dozens of remote runs while the human login was lapsed (the exact roles were not recorded). Check the human login with a timeout (`timeout 15 gcloud auth print-access-token`) instead of hanging; for warehouse work use a service-account key stored on a VM inside a throwaway container that mounts it read-only; plain SSH with an already-registered OS Login key kept working while the gcloud user token was lapsed. Management-plane actions (snapshots, instance resets) still need the human login. Hop pattern that held: tar the script and its files locally, `gcloud compute scp` the tarball plus a small hop script to the jump VM (up to 4 tries 10 s apart), run `gcloud compute ssh <jump-vm> ... --command 'bash /tmp/<hop>.sh' </dev/null`, and let the hop script copy on to the target VM with plain `scp`/`ssh` (`-o BatchMode=yes -o ConnectTimeout=20`), run and clean up; filter gcloud's banner lines out of the output.

# Evidence

Queries across 29 datasets ran through the service-account path while the human login was lapsed; dozens of remote runs through a service-account IAP hop while the human login was lapsed (2026-09-29 to 2026-10-01)[^evidence]

[^evidence]: Field evidence
