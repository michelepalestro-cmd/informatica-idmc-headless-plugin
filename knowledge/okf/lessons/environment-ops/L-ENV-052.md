---
type: "IDMC Lesson"
title: "Service-account keys never expire by default"
description: "User-managed service-account keys (for example the one an IDMC warehouse connection uses) never expire unless configured to, so old keys accumulate."
tags: ["environment-ops", "security", "403"]
x-idmc-id: "L-ENV-052"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-08"}]
stale_after: "2027-01-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Service-account keys never expire by default

User-managed service-account keys (for example the one an IDMC warehouse connection uses) never expire unless configured to, so old keys accumulate. List them (`gcloud iam service-accounts keys list --iam-account=<sa-email>`), check which hosts use a key before deleting a VM, rotate before making a repository public or moving hosts, and delete old keys once the rotation is verified. Where org policy blocks key creation (keys come out 0 bytes), grant roles to the VM's attached service account instead. Keys also die with their project: after a Google Cloud project is deleted, every user-managed key minted in it fails with `403 CONSUMER_INVALID` although the key file still parses, and a gcloud configuration whose `core/project` names the deleted project fails through the dead quota project. When you inventory keys, confirm the owning project still exists (the project id is in the key's `client_email`, which is also the `clientEmail` of an IDMC BigQuery V2 connection) with `gcloud projects describe <cloud-project>`, check `gcloud config get-value project` on every workstation and VM, and remove inert keys from hosts, secret stores and connection definitions.

# Evidence

Two never-expiring keys found; the old one had leaked and was in use from three hosts; 403 CONSUMER_INVALID from on-host keys and from a BigQuery key held for IDMC after their project had been deleted (2026-09-07)[^evidence]

[^evidence]: Field evidence
